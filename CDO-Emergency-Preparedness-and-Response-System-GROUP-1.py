def safety_tips():
    Name = input("Enter your Name: ")
    Location = input("\nEnter your Barangay (CDO only): ")
    print("( ͡° ͜ʖ ͡°)\n")

    print("Hi!", Name)
    print("You are in Barangay", Location)
    print("Here are some hotlines that you can call in case of an emergency:")
    print("COCPO (POLICE)")
    print("SMART: 0969 465 7689")
    print("GLOBE: 0927 409 4841")
    print("Social Welfare: 0915 726 4360")
    print("Bureau of Fire: 0926 752 0623")
    print("RTA: 0906 667 0806")
    print("CDRRMD(Oro Rescue): 911\n")
    print("")

    print("🧰⚠️️ Welcome to Group 1's - CDO Emergency Preparedness and Response System! ( ͡° ͜ʖ ͡°)\n")

    comments_list = []

    while True:
        print("You can type any of the listed natural disaster you're experiencing to receive safety instructions beforehand.")
        print("(Flood, Storm, Fire, Earthquake, Volcanic Eruption, Tsunami, Landslide, Heavy Rain.)")
        print("(Type 'exit' to end the program.)\n")
        situation = input("Enter a Diaster: ").lower()
        print("")

        if situation == "exit":
            print("\nThank you for visiting our system", Name)
            print("🧰️️ ❤️ Keeping you safe isn't just a duty, it's how we show our love. 💕🧰")
            print("👋 Stay safe and take care😘!\n")
            break
        
        elif situation == "volcanic eruption":
            print("🌋 VOLCANIC ERUPTION SAFETY TIPS 🌋:")
            print("- BEFORE VOLCANIC ERUPTION.")
            print("- Leave the area immediately if advised, even before visible signs appear.")
            print("- Stay away from low-lying areas where lava might flow.")
            print("- Use masks or cloth to cover your nose and mouth from ash.")
            print("- Keep windows and doors closed to prevent ash from entering.")
            print("- Prepare an emergency kit.")
            print("- Do not return until authorities declare it safe.\n")

        elif situation == "earthquake":
            print("🌍 EARTHQUAKE SAFETY GUIDE 🌍:")
            print("- Drop, cover, and hold on.")
            print("- Stay away from windows or heavy objects.")
            print("- If indoors, stay there until the shaking stops and it's safe to exit.")
            print("- If outdoors, move to an open area away from building.")
            print("- After the shaking stops, check for injuries and hazards.")
            print("- Be prepared for aftershocks.")
            print("- Follow emergency instructions from local authorities.\n")
            
        elif situation == "landslide":
            print("🪨LANDSLIDE SAFETY GUIDE 🪨:")
            print("- Watch for signs like cracks, tilting trees, or unusual sounds on slopes.")
            print("- Prepare an emergency kir.")
            print("- Evacuate early.")
            print("- Stay away from hillsides, riverbanks, and cliffs during heavy rain.")
            print("- Listen to local updates.")
            print("- After a landslide, stay cautious.")
            print("- Help others without risking your own safety.\n")

        elif situation == "flood":
           print("🌊 FLOOD SAFETY GUIDE 🌊:")
           print("- Stay informed through local alerts and weather updates.")
           print("- Prepare an emergency kit with food, water, flashlight, and first aid supplies.")
           print("- Keep important documents in a waterproof container.")
           print("- Charge your phone and power banks before the storm.")
           print("- Follow evacuation orders from local authorities.")
           print("- Help children, elderly, and persons with disabilities during emergencies.")
           print("- Stay away from rivers, canals, and landslide-prone areas.")
           print("- Do not touch electrical equipment if you are wet or standing in water.")
           print("- Wear protective clothing and sturdy shoes during cleanup.")
           print("- Check on neighbors and share information when safe to do so.\n")

            
        elif situation == "tsunami":
            print("🌊 TSUNAMI SAFETY GUIDE 🌊:")
            print("- Listen to official warnings and sirens.")
            print("-Move to higher ground or inland without waiting for confirmation.")
            print("- Do not go near the beach to watch the waves.")
            print("- Wait for authorities to declare the area safe before returning.")
            print("- Keep emergency supplies ready in case of sudden evacuation.\n")

        elif situation == "fire":
            print("🔥 FIRE SAFETY GUIDE 🔥:")
            print("- If there's smoke, stay low and crawl to safety to avoid inhaling toxic fumes.")
            print("- Always use the stairs during a fire—never take the elevator.")
            print("- Create a fire escape plan for your home and practice it with your family.")
            print("- Know at least two ways out of every room in case one exit is blocked.")
            print("- Keep emergency numbers posted and easily accessible.")
            print("- Install smoke alarms and check them regularly.")
            print("- Teach children how to stop, drop, and roll if their clothes catch fire.")
            print("- Never re-enter a burning building—wait for firefighters.")
            print("- Keep flammable items away from heat sources.")
            print("- Stay calm, act quickly, and help others if it's safe to do so.\n")

            
        elif situation == "heavy rain":
            print("🌧️ HEAVY RAIN SAFETY GUIDE ☔: ")
            print("- Stay indoors and avoid unnecessary travel.")
            print("- Clear drains and gutters to prevent flooding.")
            print("- Avoid walking or driving through floodwaters.")
            print("- Stay updated with weather forecasts and warnings.\n")

        elif situation == "storm":
            print("⛈️ STORM SAFETY GUIDE ⛈️:")
            print("- Stay indoors.")
            print("- Unplug electronics.")
            print("- Avoid using electrical appliances.")
            print("- Stay updated via radio, TV, or official weather alerts.\n")

        else:
            print("⚠️😢 Sorry, I don't have tips for that disaster. Try 'earthquake', 'flood', or 'fire'.ദ്ദി ˉ͈̀꒳ˉ͈́ )✧\n")
        
        comment = input("Do you have any comments or suggestions to improve our system? (Yes/No): ").lower()
        print(" ")
        if comment == "yes":
            list = input("Please enter your comments or suggestions: ")
            print("Thank you for your feedback!\n")
safety_tips()