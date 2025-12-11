
#11/18/2021
#Aist 2120

#-----------------------------------------------------------------------------------

import os
import PyPDF2
import shutil
import time
import json

#-----------------------------------------------------------------------------------

print()
print('-----------------------------------------'.center(60))
print('---            AIST 2120              ---'.center(60))
print('---    Start Programing Assignment 6        ---'.center(60))
print('---                                   ---'.center(60))
print('-----------------------------------------'.center(60))
print()

#-----------------------------------------------------------------------------------

path = os.getcwd()
newPath = os.path.join(path+"\\Pgm Asgn 6 Folder")
os.chdir(newPath)
path = os.getcwd()

print("Your current working directory is " + path + ".")
print()

#-----------------------------------------------------------------------------------

encryptTime = {}
pdfList = []

#-----------------------------------------------------------------------------------

path = (".\\Source")
print("Proccessing folder: " + path)
print()
print("The files contained in " + path + " are:")
print("--------------------------------------------------------------------------------")
#-----------------------------------------------------------------------------------

for folder, subfolder, files in os.walk(path):
    """ Used to list all files in source folder """
    for x in files:
        print("\t"+"- "+x)

#-----------------------------------------------------------------------------------

for file in files:
    """Find's all pdfs in source file"""

    if file.endswith(".pdf"):
        pdfList.append(file)

#-----------------------------------------------------------------------------------

os.chdir(".\\Source")

for pdf in pdfList:
    """Copies pdf's into reader object and declares writer object"""

    pdfReader = PyPDF2.PdfFileReader(pdf)   #Establishes reader object and feeds it pdf
    pdfWriter= PyPDF2.PdfFileWriter()       #Establishes writer object for later use

#-----------------------------------------------------------------------------------


    for pageNum in range(pdfReader.numPages):
        """Writes the pages from the writer object where it can be encrypted"""
        
        pageObj= pdfReader.getPage(pageNum)
        pdfWriter.addPage(pageObj)

#-----------------------------------------------------------------------------------
    
    pdfOutputFile= open("encrypted_"+pdf, "wb") #opens new writer file to write the pdf into
    startTime = time.time()
    pdfWriter.encrypt("enigma")                #Adds encryption to writer object
    endTime = time.time()
    pdfWriter.write(pdfOutputFile)              #Writes info from writer obj into file 

#-----------------------------------------------------------------------------------

    finalTime = endTime - startTime
    roundedFinal = round(finalTime, 2)
    strFinal = str(roundedFinal)
    encryptTime[pdf] = strFinal

    
#-----------------------------------------------------------------------------------
    
pdfOutputFile.close()

#-----------------------------------------------------------------------------------

path = "..\\Destination"

for pdf in pdfList:
    shutil.move("encrypted_"+pdf, path)

print("--------------------------------------------------------------------------------")
print()
print("The encrypted pdf's have been moved to the " + path + " folder.")
print()
print("The files in " + path + " are:")
print("--------------------------------------------------------------------------------")

for folder, subfolder, files in os.walk(path):
    """ Used to list all files in source folder """
    for x in files:
        print("\t"+"- "+x)
print("--------------------------------------------------------------------------------")
print()

#-----------------------------------------------------------------------------------

print("Time taken encrypt each file are as follows:")
print("--------------------------------------------------------------------------------")
for key, value in encryptTime.items():
    print(key, value)
print("--------------------------------------------------------------------------------")

#-----------------------------------------------------------------------------------

os.chdir(newPath)
jsonOutput = open("encryptTime.json", 'w')
jsonInput = json.dumps(encryptTime)
jsonOutput.write(jsonInput)
jsonOutput.close()

#-----------------------------------------------------------------------------------

print()
print("Stored time to encrypt info in encryptTime.json")

print()
print('-----------------------------------------'.center(60))
print('---            AIST 2120              ---'.center(60))
print('---    End Programing Assignment 6        ---'.center(60))
print('---                                   ---'.center(60))
print('-----------------------------------------'.center(60))
print()
"""
The enigma machine was a german cryptography device used in WW2 that was deemed unbreakable
the allies with the help of the scientist allan turring and the first computers were able to
decode the machine and gain vital info for the war saving many lives.
"""
