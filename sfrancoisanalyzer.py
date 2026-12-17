
#Name: Sephora Francois
#Assignment: Grade Analyzer
#Reflection:
#1.What I liked was the lowest drop of Y. The way i took the time to rethink this test was incredible.
#I had considered several options , but I was just too good the display
#2. always with line identations and to structure the conditions without overcomplicating the logic for  drop the lowest grade
#3. I used if statements to compare the four test and identify the lowest grade.
#I figure out how to find the minimum value by using comparisons and used if-statements to handle the conditions.
#


#1.Prompt for the person's name that the grade Analyzer
sNameSF=input("Name of person that we are calculating the grades for: ")

#3.Prompt the user to a person's 4 test scores 
iTest1SF= int (input("Test 1: "))
iTest2SF=int (input("Test 2: "))
iTest3SF=int(input("Test 3: "))
iTest4SF=int(input("Test 4: "))

#4.Prompt the user asking if the Lowest Grade and dropped the calculation
iTessSF=input("Do you wish to drop the Lowest Grade? (Y or N): " )
if iTest1SF<0 or  iTest2SF<0 or iTest3SF<0 or iTest4SF<0:
     print("Test Scores must be greater than 0")
     exit( ) 

#5.If Statement to make sure the DROP Lowest input equals Y or N 
if iTessSF != "Y" and iTessSF != "N":
    print("Enter Y or N to Drop the Lowest Grade")
    exit( )

#Drop Lowest =Y OR N 
if iTessSF == "Y":
     if iTest1SF<= iTest2SF and iTest1SF<= iTest3SF and iTest1SF <= iTest4SF:
            fMoySF= (iTest2SF + iTest3SF + iTest4SF) / 3
     elif iTest2SF <= iTest1SF and iTest2SF<=iTest3SF and iTest2SF <= iTest4SF:
          fMoySF = (iTest1SF + iTest3SF + iTest4SF) /3 
     elif iTest3SF<=iTest1SF and iTest3SF<= iTest2SF and iTest3SF <= iTest4SF:
           fMoySF  = (iTest1SF + iTest2SF +  iTest4SF) / 3
     else:
           fMoySF=(iTest1SF + iTest2SF + iTest3SF) / 3
else:
     fMoySF= ( iTest1SF + iTest2SF + iTest3SF+ iTest4SF ) / 4

#9.Determine the test average's letter grade value 
if fMoySF>=97.0:
    sLetterGradeSF="A+"
elif fMoySF>=94.0:
         sLetterGradeSF="A"
elif fMoySF>=90.0:
    sLetterGradeSF="A-"
elif fMoySF>=87.0:
    sLetterGradeSF="B+"
elif fMoySF>=84.0:
    sLetterGradeSF="B"
elif fMoySF>=80.0:
    sLetterGradeSF="B-"
elif fMoySF>=77.0:
    sLetterGradeSF="C+"
elif fMoySF>=74.0:
    sLetterGradeSF="C"
elif fMoySF>=70.0:
    sLetterGradeSF="C-"
elif fMoySF>=67.0:
    sLetterGradeSF="D+"
elif fMoySF>=64.0:
    sLetterGradeSF="D"
elif fMoySF>=60.0:
    sLetterGradeSF="D-"
else:
    sLetterGradeSF="F"

#output calculated Average and Letter Grade 
print( f"{sNameSF} test average is:  {fMoySF:.1f}")
print (f"Letter Grade for the test is:" , sLetterGradeSF)
       
    
    






