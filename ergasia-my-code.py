import math

cities = {
'IS': (20, 20),
'A': (15, 15),
'B': (25, 15),
'C': (15, 10),
'D': (10, 10),
'E': (30, 10),
'F': (30, 5),
'G': (35, 15),
}

diadromes = {
    'IS': {'A': 1, 'B': 1}, 
    'A': {'C': 1, 'IS': 1},
    'B': {'E': 2, 'IS': 1},
    'C': {'A': 1, 'D': 1, 'E': 3},
    'D': {'C': 1},
    'E': {'F': 2, 'G': 2, 'B':2, 'C':3},
    'F': {'E': 2},
    'G': {'E': 2},
}

def get_approximate_distance(city):
    end_x, end_y = cities['G']
    x1, y1 = cities[city]
    return math.sqrt((end_x - x1)**2 + (end_y - y1)**2)

metopo = [{"path": "IS", "g": 0, "f": round(get_approximate_distance('IS'), 2)}]
kleisto = []
step = 0 

while len(metopo) > 0:
    
    metopo.sort(key=lambda x: x["f"])
    
   
    if step == 0:
        metopo_str = "-" 
    else:
        metopo_str = ", ".join([f"{item['path']}({item['f']})" for item in metopo])
        
    kleisto_str = ", ".join(kleisto) if kleisto else "-"
    

    mikroskopio = metopo.pop(0) 
    current_path = mikroskopio["path"]
    current_g = mikroskopio["g"]
    current_city = current_path.split("-")[-1]
    

    print(f"ΒΗΜΑ {step}")
    print(f"Μέτωπο Αναζήτησης: {metopo_str}")
    print(f"Κλειστό Σύνολο: {kleisto_str}")
    print(f"Μικροσκόπιο: {current_path}")
    

    if current_city == 'G':
        print("Παιδιά: END STATE")
        print("     ")
        print(f"Τελική Διαδρομή: {current_path}")
        print(f"Συνολικό Κόστος: {current_g}")
        break
        

    kleisto.append(current_path)
    
    paidia = []
    

    for neighbor, cost in diadromes[current_city].items():
        new_path = current_path + "-" + neighbor
        
        if new_path in kleisto:
            continue
        new_g = current_g + cost
        new_f = new_g + get_approximate_distance(neighbor)
        
        metopo.append({"path": new_path, "g": new_g, "f": new_f})
        paidia.append(f"{new_path}({new_f})")
            
    print(f"Παιδιά: {', '.join(paidia) if paidia else '-'}")
    print("\n")
    
    step += 1