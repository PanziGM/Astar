import math
import heapq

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
    'E': {'F': 2, 'G': 2, 'B': 2, 'C': 3},
    'F': {'E': 2},
    'G': {'E': 2},
}

def get_approximate_distance(city):
    end_x, end_y = cities['G']
    x1, y1 = cities[city]
    return math.sqrt((end_x - x1)**2 + (end_y - y1)**2)

# Χρησιμοποιούμε λίστα ως heap για το μέτωπο. 
# Τα στοιχεία αποθηκεύονται ως: (f_score, current_g, "path")
# Το heapq πάντα βγάζει το στοιχείο με το μικρότερο πρώτο μέλος (f_score).
start_f = round(get_approximate_distance('IS'), 2)
metopo = [(start_f, 0, "IS")] 

kleisto = set() # Χρησιμοποιούμε set για ταχύτητα αναζήτησης O(1)
step = 0 

while metopo:
    # 1. Εξαγωγή του κόμβου με το μικρότερο f
    f, g, current_path = heapq.heappop(metopo)
    current_city = current_path.split("-")[-1]

    # [ΒΕΛΤΙΩΣΗ] Έλεγχος διπλοτύπων: Αν η πόλη έχει ήδη "κλείσει", την προσπερνάμε
    if current_city in kleisto:
        continue

    # Εκτυπώσεις για παρακολούθηση
    metopo_list_str = ", ".join([f"{item[2]}({item[0]})" for item in sorted(metopo)])
    kleisto_str = ", ".join(sorted(list(kleisto))) if kleisto else "-"
    
    print(f"ΒΗΜΑ {step}")
    print(f"Μέτωπο Αναζήτησης: {metopo_list_str if metopo_list_str else '-'}")
    print(f"Κλειστό Σύνολο (Ήδη εξερευνημένα): {kleisto_str}")
    print(f"Μικροσκόπιο: {current_path} (f={f}, g={g})")

    # 2. Έλεγχος Τερματισμού
    if current_city == 'G':
        print("Παιδιά: END STATE")
        print("-" * 60)
        print(f"Τελική Διαδρομή: {current_path}")
        print(f"Συνολικό Κόστος: {g}")
        break

    # 3. Προσθήκη στο Κλειστό Σύνολο (Πόλη, όχι διαδρομή)
    kleisto.add(current_city)
    
    paidia = []
    # 4. Επέκταση γειτόνων
    for neighbor, cost in diadromes[current_city].items():
        # Αν ο γείτονας έχει ήδη εξερευνηθεί, τον αγνοούμε
        if neighbor in kleisto:
            continue
            
        new_g = g + cost
        new_f = round(new_g + get_approximate_distance(neighbor), 2)
        new_path = current_path + "-" + neighbor
        
        heapq.heappush(metopo, (new_f, new_g, new_path))
        paidia.append(f"{neighbor}(f={new_f})")
            
    print(f"Παιδιά: {', '.join(paidia) if paidia else '-'}")
    print("-" * 60)
    
    step += 1