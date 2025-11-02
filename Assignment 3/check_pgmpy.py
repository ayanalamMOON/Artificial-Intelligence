import pgmpy.models
print("Available models:")
print([x for x in dir(pgmpy.models) if not x.startswith('_')])
