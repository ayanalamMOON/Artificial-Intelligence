/**
 * OneNote to PDF Converter - JavaScript Renderer
 * Handles HTML rendering and image capture using Puppeteer
 */

const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

/**
 * Render HTML to high-quality image
 * @param {string} htmlPath - Path to HTML file
 * @param {string} outputPath - Path for output image
 * @param {number} width - Viewport width
 * @param {number} scaleFactor - Scale factor for high DPI
 */
async function renderToImage(htmlPath, outputPath, width = 1600, scaleFactor = 2) {
    let browser;

    try {
        console.log(`Starting render: ${htmlPath} -> ${outputPath}`);
        console.log(`Width: ${width}px, Scale: ${scaleFactor}x`);

        // Launch browser
        browser = await puppeteer.launch({
            headless: 'new',
            args: [
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-dev-shm-usage',
                '--disable-accelerated-2d-canvas',
                '--disable-gpu'
            ]
        });

        const page = await browser.newPage();

        // Set viewport
        await page.setViewport({
            width: width,
            height: 2400,
            deviceScaleFactor: scaleFactor
        });

        // Load HTML file
        const htmlUrl = `file://${path.resolve(htmlPath)}`;
        await page.goto(htmlUrl, {
            waitUntil: ['load', 'networkidle0'],
            timeout: 30000
        });

        // Wait for any dynamic content
        await page.waitForTimeout(1000);

        // Execute JavaScript to ensure all content is loaded
        await page.evaluate(() => {
            // Force layout recalculation
            document.body.offsetHeight;

            // Load all images
            const images = document.querySelectorAll('img');
            return Promise.all(
                Array.from(images).map(img => {
                    if (img.complete) return Promise.resolve();
                    return new Promise((resolve, reject) => {
                        img.onload = resolve;
                        img.onerror = resolve; // Continue even if image fails
                    });
                })
            );
        });

        // Get actual content dimensions
        const dimensions = await page.evaluate(() => {
            const body = document.body;
            const html = document.documentElement;

            const height = Math.max(
                body.scrollHeight,
                body.offsetHeight,
                html.clientHeight,
                html.scrollHeight,
                html.offsetHeight
            );

            const width = Math.max(
                body.scrollWidth,
                body.offsetWidth,
                html.clientWidth,
                html.scrollWidth,
                html.offsetWidth
            );

            return { width, height };
        });

        console.log(`Content dimensions: ${dimensions.width}x${dimensions.height}`);

        // Update viewport to match content
        await page.setViewport({
            width: dimensions.width,
            height: dimensions.height,
            deviceScaleFactor: scaleFactor
        });

        // Take screenshot
        await page.screenshot({
            path: outputPath,
            type: 'png',
            fullPage: true,
            omitBackground: false
        });

        console.log(`✓ Render complete: ${outputPath}`);
        console.log(`  Dimensions: ${dimensions.width * scaleFactor}x${dimensions.height * scaleFactor}px`);

        return {
            success: true,
            width: dimensions.width * scaleFactor,
            height: dimensions.height * scaleFactor
        };

    } catch (error) {
        console.error('Render error:', error.message);
        throw error;
    } finally {
        if (browser) {
            await browser.close();
        }
    }
}

/**
 * Alternative renderer using html2canvas for complex layouts
 */
async function renderWithHtml2Canvas(htmlPath, outputPath, width = 1600) {
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();

    await page.setViewport({ width, height: 2400 });

    // Inject html2canvas
    await page.goto(`file://${path.resolve(htmlPath)}`);
    await page.addScriptTag({
        url: 'https://html2canvas.hertzen.com/dist/html2canvas.min.js'
    });

    // Render using html2canvas
    const imageData = await page.evaluate(() => {
        return new Promise((resolve) => {
            html2canvas(document.body, {
                scale: 2,
                useCORS: true,
                allowTaint: true,
                backgroundColor: '#ffffff'
            }).then(canvas => {
                resolve(canvas.toDataURL('image/png'));
            });
        });
    });

    // Save image
    const base64Data = imageData.replace(/^data:image\/png;base64,/, '');
    fs.writeFileSync(outputPath, base64Data, 'base64');

    await browser.close();

    console.log(`✓ Rendered with html2canvas: ${outputPath}`);
}

/**
 * Detect if content is very wide and needs special handling
 */
async function detectWideContent(htmlPath) {
    const browser = await puppeteer.launch({ headless: 'new' });
    const page = await browser.newPage();

    await page.goto(`file://${path.resolve(htmlPath)}`);

    const width = await page.evaluate(() => {
        return Math.max(
            document.body.scrollWidth,
            document.documentElement.scrollWidth
        );
    });

    await browser.close();

    console.log(`Detected content width: ${width}px`);
    return width;
}

// Main execution
if (require.main === module) {
    const args = process.argv.slice(2);

    if (args.length < 2) {
        console.error('Usage: node renderer.js <html-path> <output-path> [width] [scale]');
        process.exit(1);
    }

    const htmlPath = args[0];
    const outputPath = args[1];
    const width = parseInt(args[2]) || 1600;
    const scale = parseFloat(args[3]) || 2;

    renderToImage(htmlPath, outputPath, width, scale)
        .then((result) => {
            console.log('Success:', JSON.stringify(result));
            process.exit(0);
        })
        .catch((error) => {
            console.error('Failed:', error.message);
            process.exit(1);
        });
}

module.exports = {
    renderToImage,
    renderWithHtml2Canvas,
    detectWideContent
};
