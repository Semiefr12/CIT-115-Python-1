
#Name: Sephora Francois
#Assignment:Temp Converter
#Reflection:
#1.I really like this pratice ,the identation of lines of Code. I understand how if/ else/elif works ,statements better now.
#-I'm at the end of my rope.
#2. The problem I ran into is syntax indentation. You really have to pay attention to it because it's kind of confusing.
#3Explain
#how if/else works:it handles Exactly two possible paths.
#if the fisrt condition is true, the code inside if runs . if it false, the code inside else runs automatically.
#how if/elif/else works : it handles three or mare paths.It checks the if condition first.
#If that is false, it moves down to check the elif conditions one by one unil it finds a true one.
#If none match , it defaults to else block.
# I used if/elif/else because my program offered multiple menu choices.and if/else to switch between  


#Write out a welcome message with my name
print("Sephora 's Temperature Converter : ")



#Prompt user for a temperature
fTempEnteredSF=float(input("Enter a temperature: "))

 
#Prompr user to ask if temperature that was entered in For f for Fahrenheit  or C or c for Celcius
sTempTypeSF = input("Is the temp F for Fahrenheit  or C for Celcius ? " )


#if the user entered F Fahrenheit and  do the following  
 #Conversion Fahrenheit To Celsius
if sTempTypeSF== "F" or sTempTypeSF =="f":
  if  fTempEnteredSF>212:
      print ("Temp can not be > 212" )
  else :
   fConvertedCelsiusSF=(5.0 /9.0)* (fTempEnteredSF-32)
   print (f"The Celsius equivalent is : {fConvertedCelsiusSF: .1f}")

#if the user entered C Celsius and  do the following
#Conversion Celsius To Fahrenheit
elif   sTempTypeSF =="C" or sTempTypeSF=="c":
  if fTempEnteredSF> 100:
    print("Temp can not be > 100 ")
  else:
    fConvertedFareSF = ((9.0/5.0) * fTempEnteredSF )+ 32
    print(f"The Fahrenheit equivalent is : {fConvertedFareSF:.1f}")

else:
  print("You must enter a F or C")
  


       
 
