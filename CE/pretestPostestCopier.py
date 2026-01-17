import os 
import shutil

qsData = "./expQs"
vlabsExp = [
    "exp-foundation-formwork-peri-iitd",
    "exp-formwork-for-foundation-iitd",
    "exp-formwork-for-wall-iitd",
    "exp-formwork-for-column-iitd",
    "exp-formwork-beam-and-slab-using-hd-towers-iitd",
    "exp-beam-forming-formwork-iitd",
    "exp-beam-and-slab-using-flex-system-iitd",
    "exp-column-peri-iitd",
    "exp-wall-peri-iitd",
    "exp-monolithic-iitd",
]

def readAndWrite(readFrom, writeTo):
    content = ""
    with open(readFrom) as file:
        content = file.read()
        file.close()
    
    with open(writeTo, "w") as file:
        file.write(content)
        file.close()

def copyToVlabs():
    totalExps = 10
    for i in range(totalExps):
        qsCurrentExpPath = f"{qsData}/exp{i+1}"    
        vlasbCurrentPath = f"./{vlabsExp[i]}/experiment"

        copyFromPre = f"{qsCurrentExpPath}/pretest.json"
        copyFromPost = f"{qsCurrentExpPath}/posttest.json"
        copyToPre = f"{vlasbCurrentPath}/pretest.json"
        copyToPost = f"{vlasbCurrentPath}/posttest.json"

        # readAndWrite(copyFromPre, copyToPre)
        # readAndWrite(copyFromPost, copyToPost)
        shutil.copyfile(copyFromPre, copyToPre)
        shutil.copyfile(copyFromPost, copyToPost)
        
        print(copyFromPre)
        print()
        print(copyToPre)
        print()
        print(i+1)

copyToVlabs()



