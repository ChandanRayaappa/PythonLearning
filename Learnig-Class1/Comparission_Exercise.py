import sys
name ="chandanakumaraisahero"
userName_count=len(name)

if userName_count > 16 :
    print("userName is too long")
elif userName_count < 2 :
    print("userName is too short")
else :
    print("userName is valid")