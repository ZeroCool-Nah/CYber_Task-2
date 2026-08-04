import time


PIN = "9446"   


def PIN_LOCATE(PIN): 
   

    print("<" * 30)
    print("   PYTHON PIN CRACKER")
    print(">" * 30)
    print("Starting...\n")

    attempts = 0   # PIN check starts from 0000
    start_time = time.time()  

       
    for pin in range(10000):   # Define PIN range
        current_pin = f"{pin:04d}"  # Pin format is Decimal integer 
        attempts += 1

        print(f"Attempt {attempts:4}: Trying PIN {current_pin}")

        # Check if PIN matches
        if current_pin == PIN:
            end_time = time.time()

            print("\n" + "<" * 30)
            print("PIN FOUND")
            print(">" * 30)
            print(f"Correct PIN : {current_pin}")
            print(f"Attempts : {attempts}")
            print(f"Total Time Taken : {end_time - start_time:.4} seconds")
            break


PIN_LOCATE(PIN)



    