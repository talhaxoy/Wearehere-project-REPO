movies = {
    "Aile Arasında": {
        "genres": {"Comedy", "Family"},
        "showtimes": {
            "14:30": (10.00, 100),
            "17:00": (10.00, 100),
            "20:00": (10.00, 100)
        },
        "tickets_sold": 0
    },

    "7. Koğuştaki Mucize": {
        "genres": {"Drama", "Family"},
        "showtimes": {
            "13:00": (8.00, 80),
            "16:30": (8.00, 80),
            "19:30": (8.00, 80)
        },
        "tickets_sold": 0
    },

    "G.O.R.A.": {
        "genres": {"Science Fiction", "Comedy", "Adventure"},
        "showtimes": {
            "15:00": (9.00, 120),
            "18:00": (9.00, 120),
            "21:00": (9.00, 120)
        },
        "tickets_sold": 0
    }
}

snacks = [
    {"name": "Popcorn", "price": 6},
    {"name": "Cola", "price": 3.50},
    {"name": "Water", "price": 2}
]
fees = [0.05, 0.02, 0.01]
global current_order, snack_order
customer_history = {}

def add_movie():
    added_movies = input("Film adını giriniz: ")
    if added_movies in movies:
        print("Bu film zaten mevcut!")          
        return
    added_movies_type = input("Filmin türünü giriniz: ")
    genres = set(added_movies_type.split(","))
    movies[added_movies]= {
          "genres":genres,
          "showtimes":{},
          "tickets_sold":0      
    }
    show_time={}
    number_of_showtime = int(input("kac gosterim olacagini giriniz:"))
    
    for item in range(number_of_showtime):
          time=input("gosterimin saatini giriniz: ")
          price=float(input("Bilet fiyatini giriniz: "))
          capacity=int(input("Koltuk kapasitesini giriniz:"))
          show_time[time]=(price,capacity)
    movies[added_movies]["showtimes"] = show_time
    print(f"{added_movies}` basariyla eklendi.")

def search_movie():
    print("1-Ture gore arama")
    print("2-Bilet fiyatina gore arama")
    choicee = int(input("Lutfen seciminizi giriniz!"))
    movies_found= set()
    if(choicee == 1):
        search_genre= input("Aramak istediginiz filmin turunu giriniz: ")
        for movie,details in movies.items():
            if search_genre in details["genres"]:
                  print(movie) 

    elif (choicee == 2):
         max_price=float(input("Maksimum bilet fiyatini giriniz: "))
         for movie,details in movies.items():
              for time,showtime in details["showtimes"].items():
                   price= showtime[0]
                   if price<=max_price:
                        movies_found.add(movie)
         if len(movies_found) > 0:
            for movie in movies_found:
               print(movie)
         else:
               print("Bu fiyatta film bulunamadi!")

def book_ticket():
    customer_name = input("Musteri adini giriniz: ")
    movie_name = input("Film adini giriniz: ")

    # Filmin sistemde olup olmadigini kontrol et
    if movie_name not in movies:
        print("Bu film sistemde bulunamadi!")
        return

    # Filmin gosterim saatlerini goster
    print("\nGosterim saatleri:")

    for time, showtime in movies[movie_name]["showtimes"].items():
        price = showtime[0]
        capacity = showtime[1]

        print(time, "-", price, "Euro -", capacity, "koltuk")

    selected_time = input("Gostermek istediginiz saati seciniz: ")

    if selected_time not in movies[movie_name]["showtimes"]:
        print("Gecersiz gosterim saati!")
        return

    price, capacity = movies[movie_name]["showtimes"][selected_time]

    ticket_amount = int(input("Kac bilet istiyorsunuz? "))

    if ticket_amount <= 0:
        print("Gecerli bir bilet sayisi giriniz!")
        return

    if ticket_amount > capacity:
        print("Yeterli bos koltuk bulunmamaktadir!")
        return

    order = {
        "customer": customer_name,
        "movie": movie_name,
        "time": selected_time,
        "ticket_amount": ticket_amount,
        "ticket_price": price
    }

    print("\nRezervasyon basarili!")
    print("Musteri:", customer_name)
    print("Film:", movie_name)
    print("Saat:", selected_time)
    print("Bilet sayisi:", ticket_amount)
    print("Toplam:", ticket_amount * price, "Euro")

    return order


def order_snacks():
    snack_order = []

    print("\n--- BUFE MENU ---")

    for index, snack in enumerate(snacks, start=1):
        print(index, "-", snack["name"], "-", snack["price"], "Euro")

    while True:
        choice = input("\nUrun numarasini giriniz (bitirmek icin 0): ")

        if choice == "0":
            break

        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(snacks):
            print("Gecersiz urun secimi!")
            continue

        selected_snack = snacks[int(choice) - 1]

        quantity = int(input("Kac adet istiyorsunuz? "))

        if quantity <= 0:
            print("Lutfen gecerli bir miktar giriniz!")
            continue

        order_item = {
            "name": selected_snack["name"],
            "price": selected_snack["price"],
            "quantity": quantity
        }

        snack_order.append(order_item)

        print(quantity, "adet", selected_snack["name"], "siparise eklendi.")

    return snack_order

def checkout():
    if current_order is None:
        print("Once bilet rezervasyonu yapmalisiniz!")
        return

    movie = current_order["movie"]
    time = current_order["time"]
    amount = current_order["ticket_amount"]
    price = current_order["ticket_price"]
    customer = current_order["customer"]

    ticket_total = amount * price

    snack_total = 0

    for item in snack_order:
        snack_total += item["price"] * item["quantity"]

    total = ticket_total + snack_total

    # Ucretleri sirayla uygula
    total = total * 1.05
    total = total * 1.02
    total = total * 1.01

    print("\n--- RECEIPT ---")
    print("Customer:", customer)
    print("Movie:", movie)
    print("Showtime:", time)
    print("Ticket total:", ticket_total)
    print("Snack total:", snack_total)
    print("Total with fees:", round(total, 2))

    # Koltuk sayisini guncelle
    price, capacity = movies[movie]["showtimes"][time]

    movies[movie]["showtimes"][time] = (price, capacity - amount)

    # Satilan bilet sayisini guncelle
    movies[movie]["tickets_sold"] += amount

    # Musteri gecmisine kaydet
    if customer not in customer_history:
        customer_history[customer] = []

    customer_history[customer].append({
    "movie": movie,
    "time": time,
    "ticket_amount": amount,
    "final_total": round(total, 2)
})

    print("Odeme basarili!")

    current_order = None
    snack_order = []

def customer_history_function():

    customer = input("Musteri adini giriniz: ")

    if customer in customer_history:

        print("\n--- MUSTERI GECMISI ---")

        for order in customer_history[customer]:

            print("Film:", order["movie"])
            print("Saat:", order["time"])
            print("Bilet sayisi:", order["ticket_amount"])
            print("Toplam:", order["final_total"], "Euro")
            print("----------------------")

    else:
        print("Bu musteriye ait herhangi bir siparis bulunamadi!")

def popularity_report():

    print("\n--- POPULARITY REPORT ---")

    sorted_movies = sorted(
        movies.items(),
        key=lambda item: item[1]["tickets_sold"],
        reverse=True
    )

    for movie, details in sorted_movies:
        print(movie, "-", details["tickets_sold"], "tickets sold")

while(True):
    print("Movie Theater Booking System")
    print("Hosgeldiniz")
    print("1- Film Yonetimi")
    print("2- Film Arama")
    print("3- Bilet Rezervasyonu")
    print("4- Bufe Siparisleri")
    print("5- Odeme islemleri")
    print("6- Musteri Gecmisi")
    print("7- Populerlik Raporu")
    print("8- Cikis Yap")
    choice=int(input("lutfen yapmak istediginiz islemi seciniz:"))

    if   (choice == 1):
        add_movie()
    elif (choice == 2):
        search_movie()
    elif (choice == 3):
        book_ticket()
    elif (choice == 4):
        order_snacks()
    elif (choice == 5):
        checkout() 
    elif (choice == 6):
        customer_history_function():
    elif (choice == 7):
         popularity_report()
    elif (choice == 8):
            print("Iyi Seyirler Dileriz")
            break
    else:
        print("Lutfen Gecerli Bir Numara Giriniz!")