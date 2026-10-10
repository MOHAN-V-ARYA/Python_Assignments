#  smart trafic light simulator for a busy city the sysytem simulates
#  traffic signals at differemt roads interasectoin and the change their 
# color simentaneously  for each intersection
#  
#  two list n(north), s(south) , e(east), w(west)&ew(eastwest),ns(norhtsouth)
#  each direction can have a light that is red,yellow,green
#
# example market_street={ns='green',ew:'red'}

# intersection= {
#     "market_street": {"ns": "green","ew": "red"}
# }
# def change_lights(inter):
#     assert inter["ns"] in ["red", "yellow", "green"]
#     assert inter["ew"] in ["red", "yellow", "green"]

#     if inter["ns"] == "green":
#         inter["ns"] = "yellow"
#         inter["ew"] = "red"

#     elif inter["ns"] == "yellow":
#         inter["ns"] = "red"
#         inter["ew"] = "green"

#     elif inter["ew"] == "green":
#         intersection["ew"] = "yellow"
#         intersection["ns"] = "red"

#     elif inter["ew"] == "yellow":
#         inter["ew"] = "red"
#         inter["ns"] = "green"
#  assert not (
#         intersection["ns"] == "green"
#         and intersection["ew"] == "green"
#     )


# for name, lights in intersection.items():
#     print(f"\n{name}")
#     print("Before:", lights)
#     change_lights(lights)
#     print("After :", lights)




inter = {}

name = input("Enter intersection name: ")

ns = input("Enter NS light (red/yellow/green): ").lower()
ew = input("Enter EW light (red/yellow/green): ").lower()

inter[name] = {
    "ns": ns,
    "ew": ew
}


def change_lights(inter):

    assert inter["ns"] in ["red", "yellow", "green"]
    assert inter["ew"] in ["red", "yellow", "green"]

    # Both cannot be green
    assert not (
        inter["ns"] == "green"
        and inter["ew"] == "green"
    )
    assert 'red' in inter.values(),"Neither light is red " + str(inter)

    if inter["ns"] == "green":
        inter["ns"] = "yellow"
        inter["ew"] = "red"

    elif inter["ns"] == "yellow":
        inter["ns"] = "red"
        inter["ew"] = "green"

    elif inter["ew"] == "green":
        inter["ew"] = "yellow"
        inter["ns"] = "red"

    elif inter["ew"] == "yellow":
        inter["ew"] = "red"
        inter["ns"] = "green"


for name, lights in inter.items():

    print(f"\n{name}")
    print("Before:", lights)

    change_lights(lights)

    print("After :", lights)