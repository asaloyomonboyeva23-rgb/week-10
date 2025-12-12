shipment_list = [
    "New York|Box101|50",
    "Chicago|Box102|20",
    "New York|Box103|30",
    "Miami|Box104|15",
    "Chicago|Box105|45",
    "New York|Box106|10"
]

def group_packages(shipment_list):
    packages_dic = {}
    for i in shipment_list :
        parts = i.split("|")
        city = parts[0]
        package_id = parts[1]
        weight = int(parts[2])
        if city not in packages_dic :
            packages_dic[city] = []
        packages_dic[city].append((package_id , weight))
    return  packages_dic
def calculate_truck_loads(packages_dic):
    for city , package in packages_dic.items():
        total = 0
        for item_id , weight in package:
            total += weight
        print(f"{city} : {total} kg total")
result = group_packages(shipment_list)
calculate_truck_loads(result)

