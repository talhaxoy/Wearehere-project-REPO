Number = int(input("Enter your 4 digit number:"))
def number_to_word(Number):
    ones=["","One","Two","Tree","Four","Five","Six","Seven","Nine"]
    tens=["","Ten","Twenty","Thirt","Forty","Fifty","Sixty","Seventy","Ninety"]

    if not (1000<= Number <= 9999):
        return "Pls enter 4 digit number!"

    one_digit = Number % 10
    ten_digit =(Number // 10) % 10
    hundred_digit = (Number // 100) %10
    thousand_digit = Number // 1000 

    result=""
    if (thousand_digit > 0):
        result+=f"{ones[thousand_digit]} thousand"
    if (hundred_digit > 0):
        result+=f"{ones[hundred_digit]} hundred"
    if (ten_digit>0):
        result +=f"{tens[ten_digit]}"
    if (one_digit>0):
        result+=f"{ones[one_digit]}"
        return result
print(number_to_word(Number)) 