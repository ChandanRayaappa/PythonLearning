#len() function
mothertongue="kannada"
print(len(mothertongue))

#Uppercase (Function chaining)
print(mothertongue.upper().isupper())

#LowwerCase
print(mothertongue.lower())

textfromAi=("Chandanakumara S or Chandana Kumara refers to multiple individuals across different"
            " professions. To identify the correct person, you'll need to provide more context about t"
            "heir field of work or location, as there are various professionals with this name including a "
            "Software Test Engineer in India, a Design Engineer in the aviation industry, an Assistant Vice"
            " President of Policy and Procedure in finance, and a Karate Instructor in the UK. ")
print(textfromAi)
print(textfromAi.find("Kumara"))

print(textfromAi.replace("Chandana","kannada"))

print('S' in textfromAi)