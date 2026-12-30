import os
import shutil
import sys
from generatepage import generatePage, generatePagesRecursive

def copyStatic(dirFrom:str, dirTo:str, firstIter:bool=False) -> None:
	if (firstIter):
		if (not (os.path.exists(dirFrom))):
			raise Exception(f"Error: Directory '{dirFrom}' doesn't exist.")
		if (os.path.exists(dirTo)):
			shutil.rmtree(dirTo)
		os.mkdir(dirTo)
		absFrom = os.path.abspath(dirFrom)
		absTo = os.path.abspath(dirTo)
		copyStatic(absFrom, absTo)
		return

	currentSub: list = os.listdir(dirFrom)
	for file in currentSub:
		currentFrom = os.path.join(dirFrom, file)
		currentTo = os.path.join(dirTo, file)

		if (os.path.isfile(currentFrom)):
			shutil.copy(currentFrom, currentTo)
		elif (os.path.isdir(currentFrom)):
			os.mkdir(currentTo)
			copyStatic(currentFrom, currentTo)

def main() -> None:
	if (len(sys.argv) > 1):
		basepath = sys.argv[1]
	else:
		basepath = "/"

	copyStatic("./static/", "./docs/", True)
	#Will have to add a "." to the start of each filepath if debugging in the src directory.
	#generatePage("./content/index.md", "./template.html", "./docs/index.html", basepath)
	generatePagesRecursive("./content", "./template.html", "./docs", basepath)

main()
