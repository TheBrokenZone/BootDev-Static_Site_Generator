import re
import os
from createnodes import markdownToHtmlNode

def extractTitle(markdown:str) -> str:
	title: str = ""

	mdLines = markdown.split("\n")
	for line in mdLines:
		if (re.match(r"# ", line)):
			title = line[1:].strip()

	if (title == ""):
		raise Exception("Error: No h1 header found.")
	return title

def generatePage(fromPath:str, templatePath:str, destPath:str, basepath) -> None:
	if ((not (os.path.exists(fromPath))) or (not (os.path.isfile(fromPath)))):
		raise Exception(f"Error: File at {fromPath} either doesn't exist or isn't readable.")
	if ((not (os.path.exists(templatePath))) or (not (os.path.isfile(templatePath)))):
		raise Exception(f"Error: File at {templatePath} either doesn't exist or isn't readable.")

	print(f"Generating page from {fromPath} to {destPath} using {templatePath}")
	absFrom = os.path.abspath(fromPath)
	absTemp = os.path.abspath(templatePath)
	absDest = os.path.normpath(os.path.join(os.getcwd(), destPath))

	with open(absFrom, "r") as f:
		mdText = f.read()
	with open(templatePath, "r") as f:
		template = f.read()

	htmlContent = markdownToHtmlNode(mdText).toHtml()
	htmlTitle = extractTitle(mdText)

	htmlPage = template.replace("{{ Title }}", htmlTitle)
	htmlPage = htmlPage.replace("{{ Content }}", htmlContent)
	htmlPage = htmlPage.replace('href="/', f'href="{basepath}')
	htmlPage = htmlPage.replace('src="/', f'src="{basepath}')

	dirsToDest = absDest.rsplit("/", 1)[0]
	os.makedirs(dirsToDest, exist_ok=True)
	with open(absDest, "w") as f:
		f.write(htmlPage)

def generatePagesRecursive(currentDirPath:str, templatePath:str, destDirPath:str, basepath) -> None:
	#Make sure everything exists
	if (not (os.path.exists(currentDirPath))):
		raise Exception(f"Error: Directory at {currentDirPath} doesn't exist.")
	if (not (os.path.exists(templatePath))):
		raise Exception(f"Error: Template file at {templatePath} doesn't exist.")
	if (not (os.path.exists(destDirPath))):
		raise Exception(f"Error: Destination as {destDirPath} doesn't exist.")

	#Get absolute filepaths, because they are nicer
	absCurr = os.path.abspath(currentDirPath)
	absTemp = os.path.abspath(templatePath)
	absDest = os.path.abspath(destDirPath)

	#Pull in the template
	with open(absTemp, "r") as f:
		template = f.read()

	#Loop through subdirectories / sub-files of current directory
	currentSub = os.listdir(absCurr)
	for file in currentSub:
		absFile = os.path.join(absCurr, file)

		#If it is a markdown file: take it in, get the title and content,
		# create a new html page, and write it to a corresponding .html file.
		if (absFile[-3:] == ".md"):
			with open(absFile, "r") as f:
				mdText = f.read()
			htmlContent = markdownToHtmlNode(mdText).toHtml()
			htmlTitle = extractTitle(mdText)

			htmlPage = template.replace("{{ Title }}", htmlTitle)
			htmlPage = template.replace("{{ Content }}", htmlContent)
			htmlPage = htmlPage.replace('href="/', f'href="{basepath}')
			htmlPage = htmlPage.replace('src="/', f'src="{basepath}')

			mdFilename = absFile.rsplit("/", 1)[1]
			htmlFilename = mdFilename.replace(".md", ".html")
			targetFile = os.path.join(absDest, htmlFilename)
			with open(targetFile, "w") as f:
				f.write(htmlPage)

		#If it is a directory: mirror that directory in the destination, then recursively call the function
		# to loop through the contents of the directory
		elif (os.path.isdir(absFile)):
			newDest = os.path.join(absDest, file)
			if (not (os.path.exists(newDest))):
				os.mkdir(newDest)
			generatePagesRecursive(absFile, absTemp, newDest, basepath)
