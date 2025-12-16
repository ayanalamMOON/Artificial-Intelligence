#import "@preview/cetz:0.4.2"

#set page(
  paper: "a4",
  margin: (x: 1in, y: 1in),
)

#set text(
  size: 12pt,
)

#set par(justify: true)

#align(center)[
  #text(size: 17pt, weight: "bold")[
    Artificial Intelligence Study Material\
    Adversarial Search Algorithms
  ]

  #v(0.5em)
  AI Syllabus Preparation

  #v(0.5em)
  #datetime.today().display()
]

#pagebreak()

#outline(indent: auto)

#pagebreak()

= Introduction to Adversarial Search

Adversarial search algorithms are used in competitive environments where two or more agents have conflicting goals. Unlike standard search problems where we seek an optimal path to a goal, adversarial search deals with situations where an opponent is actively trying to prevent us from achieving our goals.

== Key Characteristics

- *Multi-agent environment*: Two or more players
- *Zero-sum games*: One player's gain is another's loss
- *Perfect information*: Both players can see the entire game state
- *Deterministic*: No chance elements (in basic versions)

== Applications

- Chess, Checkers, Go
- Tic-Tac-Toe
- Game theory and decision making
- Resource allocation problems

#pagebreak()

= Minimax Algorithm

== Concept

The Minimax algorithm is a decision-making algorithm used in two-player zero-sum games. It assumes both players play optimally:

- *MAX player*: Tries to maximize the score
- *MIN player*: Tries to minimize the score

== Algorithm

#figure(
  rect(
    inset: 10pt,
    stroke: 1pt + rgb("#0066CC"),
    fill: rgb("#F0F8FF"),
    width: 100%,
  )[
    *Algorithm: Minimax*\
    *Parameters:* state, depth, isMaximizingPlayer

    #v(0.3em)
    ```
    if depth = 0 OR state is terminal then
        return evaluate(state)
    end

    if isMaximizingPlayer then
        maxEval ← -∞
        for each child of state do
            eval ← Minimax(child, depth-1, FALSE)
            maxEval ← max(maxEval, eval)
        end
        return maxEval
    else
        minEval ← +∞
        for each child of state do
            eval ← Minimax(child, depth-1, TRUE)
            minEval ← min(minEval, eval)
        end
        return minEval
    end
    ```
  ],
  caption: "Minimax Algorithm Pseudocode",
)

== Minimax Tree Example

#figure(
  cetz.canvas({
    import cetz.draw: *

    set-style(content: (padding: .1))

    // Define coordinate system
    let tree = (
      // Level 0 (root)
      root: (6, 8),
      // Level 1
      min1: (2, 6),
      min2: (6, 6),
      min3: (10, 6),
      // Level 2
      leaf1: (1, 4),
      leaf2: (2, 4),
      leaf3: (3, 4),
      leaf4: (5, 4),
      leaf5: (6, 4),
      leaf6: (7, 4),
      leaf7: (9, 4),
      leaf8: (10, 4),
      leaf9: (11, 4),
    )

    // Draw edges first
    line(tree.root, tree.min1)
    line(tree.root, tree.min2)
    line(tree.root, tree.min3)

    line(tree.min1, tree.leaf1)
    line(tree.min1, tree.leaf2)
    line(tree.min1, tree.leaf3)

    line(tree.min2, tree.leaf4)
    line(tree.min2, tree.leaf5)
    line(tree.min2, tree.leaf6)

    line(tree.min3, tree.leaf7)
    line(tree.min3, tree.leaf8)
    line(tree.min3, tree.leaf9)

    // Draw nodes
    circle(tree.root, radius: .4, fill: rgb("#ADD8E6"), stroke: rgb("#0000FF"))
    content(tree.root, [3])

    circle(tree.min1, radius: .4, fill: rgb("#FFB6C1"), stroke: rgb("#FF0000"))
    content(tree.min1, [3])
    circle(tree.min2, radius: .4, fill: rgb("#FFB6C1"), stroke: rgb("#FF0000"))
    content(tree.min2, [2])
    circle(tree.min3, radius: .4, fill: rgb("#FFB6C1"), stroke: rgb("#FF0000"))
    content(tree.min3, [14])

    rect(
      (tree.leaf1.at(0) - .3, tree.leaf1.at(1) - .3),
      (tree.leaf1.at(0) + .3, tree.leaf1.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf1, [3])

    rect(
      (tree.leaf2.at(0) - .3, tree.leaf2.at(1) - .3),
      (tree.leaf2.at(0) + .3, tree.leaf2.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf2, [12])

    rect(
      (tree.leaf3.at(0) - .3, tree.leaf3.at(1) - .3),
      (tree.leaf3.at(0) + .3, tree.leaf3.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf3, [8])

    rect(
      (tree.leaf4.at(0) - .3, tree.leaf4.at(1) - .3),
      (tree.leaf4.at(0) + .3, tree.leaf4.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf4, [2])

    rect(
      (tree.leaf5.at(0) - .3, tree.leaf5.at(1) - .3),
      (tree.leaf5.at(0) + .3, tree.leaf5.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf5, [4])

    rect(
      (tree.leaf6.at(0) - .3, tree.leaf6.at(1) - .3),
      (tree.leaf6.at(0) + .3, tree.leaf6.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf6, [6])

    rect(
      (tree.leaf7.at(0) - .3, tree.leaf7.at(1) - .3),
      (tree.leaf7.at(0) + .3, tree.leaf7.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf7, [14])

    rect(
      (tree.leaf8.at(0) - .3, tree.leaf8.at(1) - .3),
      (tree.leaf8.at(0) + .3, tree.leaf8.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf8, [5])

    rect(
      (tree.leaf9.at(0) - .3, tree.leaf9.at(1) - .3),
      (tree.leaf9.at(0) + .3, tree.leaf9.at(1) + .3),
      fill: rgb("#90EE90"),
      stroke: rgb("#008000"),
    )
    content(tree.leaf9, [2])

    // Legend
    content((6, 2.5), [#text(size: 9pt)[
      #box(fill: rgb("#ADD8E6"), inset: 3pt, stroke: rgb("#0000FF"))[MAX]
      #h(1em)
      #box(fill: rgb("#FFB6C1"), inset: 3pt, stroke: rgb("#FF0000"))[MIN]
      #h(1em)
      #box(fill: rgb("#90EE90"), inset: 3pt, stroke: rgb("#008000"))[Leaf]
    ]])
  }),
  caption: "Minimax Tree: MAX chooses maximum, MIN chooses minimum",
)

== Properties of Minimax

- *Completeness*: Yes, if the tree is finite
- *Optimality*: Yes, against an optimal opponent
- *Time Complexity*: $O(b^m)$ where $b$ is branching factor, $m$ is maximum depth
- *Space Complexity*: $O(b m)$ for depth-first exploration

#pagebreak()

= Alpha-Beta Pruning

== Motivation

Minimax explores all nodes in the game tree, which is computationally expensive. Alpha-Beta pruning reduces the number of nodes evaluated by eliminating branches that cannot affect the final decision.

== Key Concepts

- *Alpha ($α$)*: Best value (highest) that MAX can guarantee
- *Beta ($β$)*: Best value (lowest) that MIN can guarantee
- *Pruning condition*: If $α ≥ β$, prune the remaining branches

== Algorithm

#figure(
  rect(
    inset: 10pt,
    stroke: 1pt + rgb("#0066CC"),
    fill: rgb("#F0F8FF"),
    width: 100%,
  )[
    *Algorithm: Alpha-Beta Pruning*\
    *Parameters:* state, depth, α, β, isMaximizingPlayer

    #v(0.3em)
    ```
    if depth = 0 OR state is terminal then
        return evaluate(state)
    end

    if isMaximizingPlayer then
        maxEval ← -∞
        for each child of state do
            eval ← AlphaBeta(child, depth-1, α, β, FALSE)
            maxEval ← max(maxEval, eval)
            α ← max(α, eval)
            if β ≤ α then
                break  // Beta cutoff
            end
        end
        return maxEval
    else
        minEval ← +∞
        for each child of state do
            eval ← AlphaBeta(child, depth-1, α, β, TRUE)
            minEval ← min(minEval, eval)
            β ← min(β, eval)
            if β ≤ α then
                break  // Alpha cutoff
            end
        end
        return minEval
    end
    ```
  ],
  caption: "Alpha-Beta Pruning Algorithm",
)

== Alpha-Beta Pruning Example

#figure(
  cetz.canvas(length: 1cm, {
    import cetz.draw: *

    set-style(content: (padding: 0.1))

    // Edges
    line((6, 7.6), (2, 6.4), stroke: 1pt)
    line((6, 7.6), (6, 6.4), stroke: 1pt)
    line((6, 7.6), (10, 6.4), stroke: 1pt)

    line((2, 5.6), (1, 4.3), stroke: 1pt)
    line((2, 5.6), (2, 4.3), stroke: 1pt)
    line((2, 5.6), (3, 4.3), stroke: 1pt)

    line((6, 5.6), (5, 4.3), stroke: 1pt)
    line((6, 5.6), (6, 4.3), stroke: (dash: "dashed"))
    line((6, 5.6), (7, 4.3), stroke: (dash: "dashed"))

    line((10, 5.6), (9, 4.3), stroke: 1pt)
    line((10, 5.6), (10, 4.3), stroke: (dash: "dashed"))
    line((10, 5.6), (11, 4.3), stroke: (dash: "dashed"))

    // Root MAX node
    circle((6, 8), radius: 0.4, fill: rgb("#ADD8E6"), stroke: rgb("#0000FF"))
    content((6, 8), [3])

    // Level 1 MIN nodes
    circle((2, 6), radius: 0.4, fill: rgb("#FFB6C1"), stroke: rgb("#FF0000"))
    content((2, 6), [3])
    circle((6, 6), radius: 0.4, fill: rgb("#FFB6C1"), stroke: rgb("#FF0000"))
    content((6, 6), [2])
    circle((10, 6), radius: 0.4, fill: rgb("#FFB6C1"), stroke: rgb("#FF0000"))
    content((10, 6), [≥3])

    // Level 2 nodes
    rect((0.7, 3.7), (1.3, 4.3), fill: rgb("#90EE90"), stroke: rgb("#008000"))
    content((1, 4), [3])
    rect((1.7, 3.7), (2.3, 4.3), fill: rgb("#90EE90"), stroke: rgb("#008000"))
    content((2, 4), [12])
    rect((2.7, 3.7), (3.3, 4.3), fill: rgb("#90EE90"), stroke: rgb("#008000"))
    content((3, 4), [8])

    rect((4.7, 3.7), (5.3, 4.3), fill: rgb("#90EE90"), stroke: rgb("#008000"))
    content((5, 4), [2])
    rect((5.7, 3.7), (6.3, 4.3), fill: rgb("#D3D3D3"), stroke: (dash: "dashed"))
    content((6, 4), [X])
    rect((6.7, 3.7), (7.3, 4.3), fill: rgb("#D3D3D3"), stroke: (dash: "dashed"))
    content((7, 4), [X])

    rect((8.7, 3.7), (9.3, 4.3), fill: rgb("#90EE90"), stroke: rgb("#008000"))
    content((9, 4), [14])
    rect((9.7, 3.7), (10.3, 4.3), fill: rgb("#D3D3D3"), stroke: (dash: "dashed"))
    content((10, 4), [X])
    rect((10.7, 3.7), (11.3, 4.3), fill: rgb("#D3D3D3"), stroke: (dash: "dashed"))
    content((11, 4), [X])

    content((6, 2.5), [#text(size: 9pt)[Pruned nodes marked with X (dashed) - not evaluated]])
  }),
  caption: "Alpha-Beta Pruning: Eliminating unnecessary branches",
)

== Pruning Rules

+ *At MAX node*: Prune if $α ≥ β$ (we found a better or equal alternative)
+ *At MIN node*: Prune if $β ≤ α$ (opponent found a better or equal alternative)

== Properties of Alpha-Beta

- *Completeness*: Yes, same as minimax
- *Optimality*: Yes, returns same result as minimax
- *Best-case Time Complexity*: $O(b^(m\/2))$ (perfect ordering)
- *Worst-case Time Complexity*: $O(b^m)$ (poor ordering)
- *Space Complexity*: $O(b m)$

*Performance Gain*: With perfect move ordering, alpha-beta can search twice as deep as minimax in the same time!

#pagebreak()

= Problem Examples

== Water Jug Problem

=== Problem Statement

You have two jugs:
- Jug A: 4-liter capacity
- Jug B: 3-liter capacity

*Goal*: Measure exactly 2 liters using only these jugs.

*Operations allowed*:
+ Fill a jug completely
+ Empty a jug completely
+ Pour from one jug to another until source is empty or destination is full

=== State Representation

State = (a, b) where:
- a = amount in Jug A (0 ≤ a ≤ 4)
- b = amount in Jug B (0 ≤ b ≤ 3)

Initial State: (0, 0)\
Goal State: (2, n) or (n, 2) where n is any valid amount

=== Solution Path

#figure(
  cetz.canvas(length: 1.2cm, {
    import cetz.draw: *

    let state-node(pos, label, desc) = {
      rect(
        (pos.at(0) - 0.8, pos.at(1) - 0.4),
        (pos.at(0) + 0.8, pos.at(1) + 0.4),
        fill: rgb("#E6F2FF"),
        stroke: rgb("#0066CC"),
      )
      content(pos, text(size: 9pt)[#label\ #text(size: 8pt, fill: gray)[#desc]])
    }

    // Solution path
    state-node((2, 6), "(0, 0)", "Start")
    state-node((5, 6), "(0, 3)", "Fill B")
    state-node((8, 6), "(3, 0)", "Pour B→A")
    state-node((8, 4), "(3, 3)", "Fill B")
    state-node((5, 4), "(4, 2)", "Pour B→A")
    state-node((2, 4), "(0, 2)", "Empty A")

    // Arrows
    line((2.8, 6), (4.2, 6), stroke: 1.5pt, mark: (end: ">"))
    line((5.8, 6), (7.2, 6), stroke: 1.5pt, mark: (end: ">"))
    line((8, 5.6), (8, 4.4), stroke: 1.5pt, mark: (end: ">"))
    line((7.2, 4), (5.8, 4), stroke: 1.5pt, mark: (end: ">"))
    line((4.2, 4), (2.8, 4), stroke: 1.5pt, mark: (end: ">"))

    // Goal marker
    rect((1.2, 3.2), (2.8, 3.5), fill: rgb("#FF6B6B"), stroke: rgb("#CC0000"))
    content((2, 3.35), text(size: 9pt, fill: white, weight: "bold")[GOAL])
  }),
  caption: "Water Jug Problem: Solution Path",
)

=== State Space Diagram

#figure(
  cetz.canvas(length: 1cm, {
    import cetz.draw: *

    // Grid
    for i in range(0, 6) {
      line((i, 0), (i, 4), stroke: (paint: gray, thickness: 0.5pt))
    }
    for i in range(0, 5) {
      line((0, i), (5, i), stroke: (paint: gray, thickness: 0.5pt))
    }

    // Axes
    line((0, 0), (5.5, 0), stroke: 1.5pt, mark: (end: ">"))
    line((0, 0), (0, 4.5), stroke: 1.5pt, mark: (end: ">"))

    content((5.8, 0), text(size: 9pt)[Jug A (4L)])
    content((0, 5), text(size: 9pt)[Jug B (3L)])

    // Mark states
    circle((0, 0), radius: 0.12, fill: blue, stroke: blue)
    content((-0.5, -0.3), text(size: 8pt)[Start])

    for y in range(0, 4) {
      circle((2, y), radius: 0.12, fill: red, stroke: red)
    }
    content((2, -0.3), text(size: 8pt, fill: red)[Goal])

    // Solution path
    line((0, 0), (0, 3), stroke: (paint: blue, thickness: 2pt), mark: (end: ">"))
    line((0, 3), (3, 0), stroke: (paint: blue, thickness: 2pt), mark: (end: ">"))
    line((3, 0), (3, 3), stroke: (paint: blue, thickness: 2pt), mark: (end: ">"))
    line((3, 3), (4, 2), stroke: (paint: blue, thickness: 2pt), mark: (end: ">"))
    line((4, 2), (0, 2), stroke: (paint: blue, thickness: 2pt), mark: (end: ">"))
    line((0, 2), (2, 0), stroke: (paint: blue, thickness: 2pt), mark: (end: ">"))

    // Axis labels
    for i in range(0, 5) {
      content((i, -0.4), text(size: 7pt)[#i])
    }
    for i in range(0, 4) {
      content((-0.4, i), text(size: 7pt)[#i])
    }
  }),
  caption: "State Space: All possible (A, B) configurations",
)

#pagebreak()

== Chess - Minimax Application

=== Chess as Adversarial Search

Chess is a perfect example of adversarial search where:
- *Two players*: White (MAX) and Black (MIN)
- *Zero-sum*: One player's advantage is the other's disadvantage
- *Perfect information*: Both players see the entire board
- *Large branching factor*: Average $b ≈ 35$ moves per position
- *Deep game tree*: Average game length $≈ 40$ moves

=== Evaluation Function

Since we cannot search to the end of the game, we use an evaluation function:

$ "eval"("state") = w_1 · "material" + w_2 · "mobility" + w_3 · "position" + ... $

Common factors:
- *Material*: Piece values (Pawn=1, Knight=3, Bishop=3, Rook=5, Queen=9)
- *Mobility*: Number of legal moves available
- *Position*: Control of center, king safety, pawn structure
- *Development*: Piece activity in early game

=== Simple Chess Position Example

#figure(
  cetz.canvas(length: 0.7cm, {
    import cetz.draw: *

    // Chess board
    for x in range(0, 8) {
      for y in range(0, 8) {
        let color = if calc.rem(x + y, 2) == 0 { rgb("#F0D9B5") } else { rgb("#B58863") }
        rect((x, y), (x + 1, y + 1), fill: color, stroke: none)
      }
    }

    // Grid lines
    for i in range(0, 9) {
      line((i, 0), (i, 8), stroke: 0.5pt)
      line((0, i), (8, i), stroke: 0.5pt)
    }

    // Pieces
    content((0.5, 7.5), text(size: 11pt, weight: "bold")[bR])
    content((4.5, 7.5), text(size: 11pt, weight: "bold")[bK])
    content((7.5, 7.5), text(size: 11pt, weight: "bold")[bR])

    content((3.5, 4.5), text(size: 11pt, weight: "bold")[WQ])

    content((0.5, 0.5), text(size: 11pt, weight: "bold")[WR])
    content((4.5, 0.5), text(size: 11pt, weight: "bold")[WK])
    content((7.5, 0.5), text(size: 11pt, weight: "bold")[WR])

    // Labels
    let files = ("a", "b", "c", "d", "e", "f", "g", "h")
    for (i, f) in files.enumerate() {
      content((i + 0.5, -0.4), text(size: 8pt)[#f])
    }
    for i in range(0, 8) {
      content((-0.4, i + 0.5), text(size: 8pt)[#(i + 1)])
    }
  }),
  caption: "Simplified Chess Position: White to move (WK=White King, WQ=White Queen, WR=White Rook, bK=Black King, bR=Black Rook)",
)

=== Minimax in Chess

#figure(
  cetz.canvas(length: 1.2cm, {
    import cetz.draw: *

    let max-node(pos, label) = {
      circle(pos, radius: 0.5, fill: rgb("#ADD8E6"), stroke: rgb("#0000FF"))
      content(pos, text(size: 9pt, label))
    }

    let min-node(pos, label) = {
      circle(pos, radius: 0.5, fill: rgb("#FFB6C1"), stroke: rgb("#FF0000"))
      content(pos, text(size: 9pt, label))
    }

    let leaf-node(pos, label) = {
      circle(pos, radius: 0.4, fill: rgb("#90EE90"), stroke: rgb("#008000"))
      content(pos, text(size: 9pt, label))
    }

    // Root
    max-node((6, 7), "MAX")

    // Level 1
    min-node((2, 5), "MIN")
    min-node((6, 5), "MIN")
    min-node((10, 5), "MIN")

    // Level 2
    leaf-node((1, 3), "+5")
    leaf-node((3, 3), "-2")
    leaf-node((5, 3), "+3")
    leaf-node((7, 3), "+1")
    leaf-node((9, 3), "0")
    leaf-node((11, 3), "+2")

    // Edges
    line((6, 6.5), (2, 5.5), stroke: 1pt)
    line((6, 6.5), (6, 5.5), stroke: 1pt)
    line((6, 6.5), (10, 5.5), stroke: 1pt)

    line((2, 4.5), (1, 3.4), stroke: 1pt)
    line((2, 4.5), (3, 3.4), stroke: 1pt)
    line((6, 4.5), (5, 3.4), stroke: 1pt)
    line((6, 4.5), (7, 3.4), stroke: 1pt)
    line((10, 4.5), (9, 3.4), stroke: 1pt)
    line((10, 4.5), (11, 3.4), stroke: 1pt)

    // Edge labels
    content((3.5, 6), text(size: 7pt)[Qd5+])
    content((6, 6), text(size: 7pt)[Qe5])
    content((8.5, 6), text(size: 7pt)[Qf5])

    content((1.3, 4.2), text(size: 7pt)[capture])
    content((2.7, 4.2), text(size: 7pt)[defend])
    content((5.3, 4.2), text(size: 7pt)[exchange])
    content((6.7, 4.2), text(size: 7pt)[retreat])
    content((9.3, 4.2), text(size: 7pt)[equal])
    content((10.7, 4.2), text(size: 7pt)[pressure])
  }),
  caption: "Chess Move Tree: White (MAX) considers different queen moves",
)

#pagebreak()

== 8-Puzzle (Tiles Problem)

=== Problem Description

The 8-puzzle consists of a 3×3 grid with 8 numbered tiles and one empty space. The goal is to rearrange the tiles to match a target configuration.

#figure(
  grid(
    columns: (1fr, auto, 1fr),
    column-gutter: 1cm,
    [
      #cetz.canvas(length: 0.8cm, {
        import cetz.draw: *

        for i in range(0, 4) {
          line((i, 0), (i, 3), stroke: 1.5pt)
          line((0, i), (3, i), stroke: 1.5pt)
        }

        content((0.5, 2.5), text(size: 14pt, weight: "bold")[1])
        content((1.5, 2.5), text(size: 14pt, weight: "bold")[2])
        content((2.5, 2.5), text(size: 14pt, weight: "bold")[3])
        content((0.5, 1.5), text(size: 14pt, weight: "bold")[4])
        content((1.5, 1.5), text(size: 14pt, weight: "bold")[6])
        content((2.5, 1.5), text(size: 14pt, weight: "bold")[8])
        content((0.5, 0.5), text(size: 14pt, weight: "bold")[7])
        content((1.5, 0.5), text(size: 14pt, weight: "bold")[5])
        rect((2, 0), (3, 1), fill: gray.lighten(60%), stroke: 1.5pt)
      })
      #align(center)[*Initial State*]
    ],
    [
      #align(center + horizon)[
        #text(size: 24pt)[→]
      ]
    ],
    [
      #cetz.canvas(length: 0.8cm, {
        import cetz.draw: *

        for i in range(0, 4) {
          line((i, 0), (i, 3), stroke: 1.5pt)
          line((0, i), (3, i), stroke: 1.5pt)
        }

        content((0.5, 2.5), text(size: 14pt, weight: "bold")[1])
        content((1.5, 2.5), text(size: 14pt, weight: "bold")[2])
        content((2.5, 2.5), text(size: 14pt, weight: "bold")[3])
        content((0.5, 1.5), text(size: 14pt, weight: "bold")[4])
        content((1.5, 1.5), text(size: 14pt, weight: "bold")[5])
        content((2.5, 1.5), text(size: 14pt, weight: "bold")[6])
        content((0.5, 0.5), text(size: 14pt, weight: "bold")[7])
        content((1.5, 0.5), text(size: 14pt, weight: "bold")[8])
        rect((2, 0), (3, 1), fill: gray.lighten(60%), stroke: 1.5pt)
      })
      #align(center)[*Goal State*]
    ],
  ),
  caption: "8-Puzzle: Initial and Goal States",
)

=== State Representation

- *State*: 3×3 matrix of numbers 0-8 (0 represents empty)
- *Actions*: Move blank up, down, left, or right
- *Branching factor*: 2-4 (depending on blank position)

=== Search Tree Example

#figure(
  cetz.canvas(length: 1cm, {
    import cetz.draw: *

    let puzzle-node(pos, tiles) = {
      let base-x = pos.at(0) - 0.9
      let base-y = pos.at(1) - 0.9

      // Draw grid
      for i in range(0, 4) {
        line((base-x + i * 0.6, base-y), (base-x + i * 0.6, base-y + 1.8), stroke: 0.8pt)
        line((base-x, base-y + i * 0.6), (base-x + 1.8, base-y + i * 0.6), stroke: 0.8pt)
      }

      // Fill tiles
      for (i, tile) in tiles.enumerate() {
        let row = calc.quo(i, 3)
        let col = calc.rem(i, 3)
        let x = base-x + col * 0.6 + 0.3
        let y = base-y + (2 - row) * 0.6 + 0.3

        if tile != "" {
          content((x, y), text(size: 7pt, weight: "bold")[#tile])
        } else {
          rect((x - 0.3, y - 0.3), (x + 0.3, y + 0.3), fill: gray.lighten(60%), stroke: none)
        }
      }
    }

    // Root
    puzzle-node((6, 8), ("1", "2", "3", "4", "6", "8", "7", "5", ""))

    // Children
    puzzle-node((2, 5), ("1", "2", "3", "4", "6", "", "7", "5", "8"))
    puzzle-node((6, 5), ("1", "2", "3", "4", "6", "8", "7", "", "5"))
    puzzle-node((10, 5), ("1", "2", "3", "4", "", "8", "7", "6", "5"))

    // Edges
    line((6, 6.8), (2, 5.9), stroke: 1pt)
    line((6, 6.8), (6, 5.9), stroke: 1pt)
    line((6, 6.8), (10, 5.9), stroke: 1pt)

    // Edge labels
    content((3.5, 6.5), text(size: 7pt)[right])
    content((6, 6.5), text(size: 7pt)[left])
    content((8.5, 6.5), text(size: 7pt)[down])
  }),
  caption: "8-Puzzle: Search tree showing possible moves from initial state",
)

=== Heuristic Functions

For informed search (A\*), we use heuristics:

*1. Manhattan Distance:*
$ h_1 (n) = sum_(i=1)^8 |x_i - x_("goal")| + |y_i - y_("goal")| $

*2. Misplaced Tiles:*
$ h_2 (n) = "number of tiles not in goal position" $

*Example calculation for initial state:*
- Tile 6 should be at (2,1), currently at (1,1): distance = 1
- Tile 8 should be at (1,0), currently at (2,1): distance = 2
- Tile 5 should be at (1,1), currently at (1,0): distance = 1
- Manhattan distance = 1 + 2 + 1 = 4

#pagebreak()

= Comparison Table

#figure(
  table(
    columns: (auto, auto, auto, auto),
    align: center + horizon,
    table.header([*Property*], [*Minimax*], [*Alpha-Beta*], [*Search Type*]),
    [Complete], [Yes], [Yes], [DFS/BFS],
    [Optimal], [Yes], [Yes], [Depends],
    [Time Complexity], [$O(b^m)$], [$O(b^(m\/2))$ best], [Varies],
    [Space Complexity], [$O(b m)$], [$O(b m)$], [Varies],
    [Game Tree], [Full], [Pruned], [N/A],
    [Use Case], [Small games], [Large games], [All problems],
  ),
  caption: "Algorithm Comparison",
)

= Key Takeaways

== Minimax

- Explores entire game tree
- Assumes optimal play by both players
- MAX maximizes utility, MIN minimizes it
- Guaranteed to find optimal move
- Computationally expensive for deep trees

== Alpha-Beta Pruning

- Optimization of minimax
- Eliminates branches that won't affect final decision
- Returns same result as minimax
- Can double effective search depth
- Move ordering critical for best performance

== Problem-Solving Strategies

- *State representation*: Define clear, complete states
- *Operators*: Define all legal actions
- *Goal test*: Specify termination condition
- *Heuristics*: Use domain knowledge to guide search
- *Trade-offs*: Balance completeness, optimality, and efficiency

= Practice Problems

+ Apply minimax to a Tic-Tac-Toe position and determine the optimal move
+ Calculate how many nodes are pruned using alpha-beta on a given game tree
+ Solve the 4-gallon, 3-gallon jug problem to measure exactly 2 gallons
+ Calculate Manhattan distance for a given 8-puzzle configuration
+ Implement alpha-beta pruning with different move orderings and compare performance
+ Design an evaluation function for a simplified chess position
