# An agent run cannot make a live Pi model call

project gotcha

the run's HOME is a run home without Pi's auth.json, so `pi -p` says "No API key found"; check Pi live through `hulahoop doctor`'s tools line or from a person's shell.
