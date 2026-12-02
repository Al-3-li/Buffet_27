import requests

name= input("What pokemon would you like to learn about? ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/" + name).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
height= str(pokemon["height"])
weight=str(pokemon["weight"])
be=str(pokemon["base_experience"])
ore=str(pokemon["order"])
print(name)
print("Type: " + pokemon["types"][0]["type"]["name"])
print("Height: " + height)
print("Weight: " + weight)
print("Base Experience: " + be)
print("Order: " + ore)