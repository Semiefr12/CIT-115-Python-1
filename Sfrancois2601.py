
#Coding 10/11/2026

#7.Sephora Francois
#Planetary Weights
# Reflection :
#    Share three things I learned on this assignment:
#    1. What I liked about this assignment was the introduction to terms such as floating-point arithmetic operations
# and different arithmetics operations.I liked the lines of Code.

#    2. There was not much  I didn't like. But displaying the output wasn't easy, especially the alignment (text and numbers )

#    3. I used f_ string and formatting options to align text and numbers.
#I used: <40,<41,<42,<44 to left align text within a field of a specified width
#I used >10 to right-align numbers within a 10 character field
#and used character with comma thousands separators and
#.2f to dispaly numbers  decimal positions  with two decimal places.Output easy.

#Declaring Named Constants CAPITAL LETTERS
MERCURY= 0.38
VENUS= 0.91
MOON = 0.165
MARS= 0.38
JUPITER = 2.34
SATURN= 0.93
URANUS = 0.92
NEPTUNE = 1.12
PLUTO= 0.066


 #3Prompt User for Name &  Earth Weight what data types
namesSF = input('Enter the name : ')
weightEarthiSF = input ("Enter your weight :")

#4 Convert entered weight to numeric data type
EarthWeightfSF = float(weightEarthiSF)

#5Multiply Earth Weight by each Surface Grav Factor 
MercuryWSF =EarthWeightfSF* MERCURY
VenusWSF = EarthWeightfSF * VENUS
MoonWSF = EarthWeightfSF * MOON
MarsWSF= EarthWeightfSF* MARS
JupiterWSF = EarthWeightfSF * JUPITER
SaturnWSF =EarthWeightfSF * SATURN
UranusWSF = EarthWeightfSF * URANUS
NeptuneWSF = EarthWeightfSF * NEPTUNE
PlutoWSF= EarthWeightfSF * PLUTO

#6 Output needs to be formatted lined up exactly
print (f"{namesSF}, here are your weights on your Solar System's planets :")
print ("=" * 60)

#Output formattted to 2 decimals points and width of 10
print (f"{'W. on Mercury:':<40}{MercuryWSF : >10.2f}")
print (f"{'W. on Venus:':<40} {VenusWSF:>10.2f}")
print (f"{'W. on Moon:' :<40} {MoonWSF:>10.2f}")
print (f"{'W. on Mars:':<40}  {MarsWSF:>10.2f}")
print (f"{'W. on Jupiter:':<42}{JupiterWSF:>10.2f}")
print (f"{'W. on  Saturn:':<42}{SaturnWSF:>10.2f}")
print (f"{'W. on  Uranus:':<41}{UranusWSF:>10.2f}")
print (f"{'W. on  Neptune:':<40}{NeptuneWSF:>10.2f}")
print (f"{'W. on  Pluto:':<44}{PlutoWSF:>10.2f}")



