#File Handling
my_File=open("C:\\Users\\CHANDAN KUMARa\\PycharmProjects\\Learnings\\FileHandling\\test.txt")
content=my_File.read()
print(content)
my_File.seek(0)
my_File.close()

my_File1=open("C:\\Users\\CHANDAN KUMARa\\PycharmProjects\\Learnings\\FileHandling\\test1.txt","w+")
statemt="Govinda hari Govinda"
my_File1.write(statemt)
my_File1.seek(0)
data=my_File1.read()
print(data)
