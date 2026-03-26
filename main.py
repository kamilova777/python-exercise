# 1-masala
yashash_manzil={
    "kocha":"Navqiron",
    "mahalla":"Chinobod",
    "tuman":"xiva",
    "viloyat":"xorazm",
}

print(" ")

print(f"{yashash_manzil.get('kocha').title()} ko'chasi, {yashash_manzil.get('mahalla').title()} mahallasi, {yashash_manzil.get('tuman').title()} tumani, {yashash_manzil.get('viloyat').title()} viloyati")
print(" ")

# 2-masala
# Katta xarflar bilan

for kalit,qiymat in yashash_manzil.items():
   print(f"{kalit.title()} : {qiymat.upper()}")

print(" ")

# Kichik xarflar bilan
for kalit,qiymat in yashash_manzil.items():
   print(f"{kalit.title()} : {qiymat.lower()}")
   
print(" ")
# Birinchi xarfini katta bilan
print(yashash_manzil.get("kocha").title())

# 3-masala

print(" ")
for kalit,qiymat in yashash_manzil.items():
   print(f"{kalit.title()} : {qiymat.title()}")
   

