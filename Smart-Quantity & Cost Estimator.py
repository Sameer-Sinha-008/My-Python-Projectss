print("===========================================================")
print("             SMART QUANTITY & COST ESTIMATOR     ")
print("===========================================================")

while True:
    print("\n--- CHOOSE ITEM TYPE ---")
    print("1. Solid (kg / grams)")
    print("2. Liquid (Litre / ml) [With Density & Mass-Volume Conversion]")
    print("3. Exit Program")
    
    choice = input("Enter your choice (1/2/3): ")
    
    if choice == '3':
        print("Exiting program. Thank you! 👋")
        break
        
    if choice not in ['1', '2']:
        print("❌ Invalid choice! Please enter 1, 2, or 3.")
        continue

    # Step 1: User enters base reference price and quantity
    print("\n--- ENTER BASE DETAILS ---")
    try:
        base_price = float(input("Enter total price (in ₹, e.g., 38.75): "))
        if base_price <= 0:
            print("❌ Error: Price 0 ya negative nahi ho sakti!")
            continue
        
        if choice == '1': # Solid
            print("Select base quantity unit:")
            print("  a. Grams (g)")
            print("  b. Kilograms (kg)")
            unit_choice = input("Enter unit (a/b): ").lower()
            
            base_qty = float(input("Enter quantity value: "))
            if base_qty <= 0:
                print("❌ Error: Quantity 0 ya negative nahi ho sakti!")
                continue
                
            if unit_choice == 'b':
                base_qty = base_qty * 1000  # Convert kg to grams
            
            unit_cost = base_price / base_qty  # Cost per 1 gram
            print(f"💡 Calculated: 1 gram ka price = ₹{unit_cost:.4f}")
            
        elif choice == '2': # Liquid with Density
            print("\nSelect liquid type for accurate density conversion:")
            print("  1. Water (1L = 1000g)")
            print("  2. Milk (1L = 1030g)")
            print("  3. Cooking Oil (1L ≈ 915g)")
            print("  4. Custom Liquid")
            liq_type = input("Choose liquid (1/2/3/4): ")
            
            density_multiplier = 1.0  # Default water
            if liq_type == '2':
                density_multiplier = 1.03
            elif liq_type == '3':
                density_multiplier = 0.915
            elif liq_type == '4':
                custom_wt = float(input("Enter weight in grams for 1 Litre (1000 ml): "))
                if custom_wt <= 0:
                    print("❌ Error: Invalid density weight!")
                    continue
                density_multiplier = custom_wt / 1000.0

            print("\nSelect base rate unit provided by shopkeeper:")
            print("  a. Volume basis (ml / Litre)")
            print("  b. Mass basis (grams / kg)")
            base_unit_type = input("Enter option (a/b): ").lower()
            
            if base_unit_type == 'a':
                print("Select volume unit:")
                print("  a. Millilitres (ml)")
                print("  b. Litres (L)")
                vol_unit = input("Choose unit (a/b): ").lower()
                
                base_qty = float(input("Enter quantity value: "))
                if base_qty <= 0:
                    print("❌ Error: Quantity 0 ya negative nahi ho sakti!")
                    continue
                
                if vol_unit == 'b':
                    base_qty *= 1000  # Convert Litres to ml
                
                unit_cost = base_price / base_qty  # Cost per 1 ml
                print(f"💡 Calculated: 1 ml ka price = ₹{unit_cost:.4f}")
                
            elif base_unit_type == 'b':
                print("Select mass unit:")
                print("  a. Grams (g)")
                print("  b. Kilograms (kg)")
                wt_unit = input("Choose unit (a/b): ").lower()
                
                base_qty = float(input("Enter quantity value: "))
                if base_qty <= 0:
                    print("❌ Error: Quantity 0 ya negative nahi ho sakti!")
                    continue
                
                if wt_unit == 'b':
                    base_qty *= 1000  # Convert kg to grams
                
                base_volume_ml = base_qty / density_multiplier
                unit_cost = base_price / base_volume_ml  # Cost per 1 ml
                print(f"💡 Calculated (via Density): 1 ml ka price = ₹{unit_cost:.4f}")
            else:
                print("❌ Invalid option selected!")
                continue

    except ValueError:
        print("❌ Invalid input! Please enter valid numbers only.")
        continue

    # Step 2: Calculation choice
    print("\n--- WHAT DO YOU WANT TO CALCULATE? ---")
    print("1. Money to Quantity (Paise se kitna milega)")
    print("2. Quantity to Money (Kitni quantity ka kitna paisa)")
    
    calc_choice = input("Enter calculation choice (1/2): ")

    if calc_choice == '1':
        try:
            target_money = float(input("Enter your total money (in ₹): "))
            if target_money <= 0:
                print("❌ Error: Money 0 ya negative nahi ho sakti!")
                continue
            
            if choice == '1': # Solid
                total_qty = target_money / unit_cost
                if total_qty >= 1000:
                    print(f"✅ Result: ₹{target_money} mein {total_qty/1000:.3f} kg ({total_qty:.1f} g) milega.")
                else:
                    print(f"✅ Result: ₹{target_money} mein {total_qty:.1f} grams milega.")
            else: # Liquid
                total_ml = target_money / unit_cost
                equivalent_grams = total_ml * density_multiplier
                
                # Yahan user se puchenge ki output kis format mein chahiye
                print("\nAapko output kis format mein chahiye?")
                print("  a. Volume (ml / Litre)")
                print("  b. Mass / Weight (grams / kg)")
                out_format = input("Choose format (a/b): ").lower()
                
                if out_format == 'b':
                    if equivalent_grams >= 1000:
                        print(f"✅ Result: ₹{target_money} mein {equivalent_grams/1000:.3f} kg ({equivalent_grams:.1f} g) weight milega.")
                    else:
                        print(f"✅ Result: ₹{target_money} mein {equivalent_grams:.1f} grams weight milega.")
                else:
                    if total_ml >= 1000:
                        print(f"✅ Result: ₹{target_money} mein {total_ml/1000:.3f} Litres ({total_ml:.1f} ml) volume milega.")
                    else:
                        print(f"✅ Result: ₹{target_money} mein {total_ml:.1f} ml volume milega.")
        except ValueError:
            print("❌ Invalid amount entered!")

    elif calc_choice == '2':
        try:
            if choice == '1':
                target_qty = float(input("Enter desired quantity in grams: "))
                if target_qty <= 0:
                    print("❌ Error: Target quantity 0 ya negative nahi ho sakti!")
                    continue
                total_cost = target_qty * unit_cost
                print(f"✅ Result: {target_qty} grams ka total bill = ₹{total_cost:.2f}")
            else:
                print("Select requirement unit type (Aapko kitni quantity chahiye):")
                print("  a. Volume (ml / Litre)")
                print("  b. Weight/Mass (grams / kg)")
                req_type = input("Choose (a/b): ").lower()
                
                req_val = float(input("Enter required quantity value: "))
                if req_val <= 0:
                    print("❌ Error: Quantity 0 ya negative nahi ho sakti!")
                    continue
                
                if req_type == 'a':
                    print("Select unit:")
                    print("  a. Millilitres (ml)")
                    print("  b. Litres (L)")
                    u_choice = input("Choose (a/b): ").lower()
                    if u_choice == 'b':
                        req_val *= 1000
                    req_ml = req_val
                else:
                    print("Select unit:")
                    print("  a. Grams (g)")
                    print("  b. Kilograms (kg)")
                    u_choice = input("Choose (a/b): ").lower()
                    if u_choice == 'b':
                        req_val *= 1000
                    # Mass to volume conversion via density
                    req_ml = req_val / density_multiplier
                    
                total_cost = req_ml * unit_cost
                print(f"✅ Result: Total bill = ₹{total_cost:.2f}")
        except ValueError:
            print("❌ Invalid quantity entered!")
            
    else:
        print("❌ Invalid calculation choice!")

    print("\n-----------------------------------------------------------")
    cont = input("Do you want to calculate another item? (y/n): ").lower()
    if cont != 'y':
        print("Thank you for using Smart Estimator! Bye-bye! 🚀")
        break
