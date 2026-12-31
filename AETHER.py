import time
#MADE BY KYMANI LC HARGERS @_.dovesecret._ ON TIKTOK AND Kymani-mp4 on GITHUB!
while True:
    print("Hello, Welcome to Digital Prayers ALPHA 0.1.1")
    time.sleep(0.5)

    choice = input("Type your religion: ").strip().lower()
    print("Option Chosen:", repr(choice))
    time.sleep(1)

    if "hindu" in choice or "dharma" in choice:
        time.sleep(0.5)
        print("Hinduism chosen. Type the number for what you want.")
        print("Choices:")
        print("1. Mala")
        print("2. Bhagavad Gita/Books")
        print("3. Resources")
        print("4. Digital Temple")
        print("5. Chatrooms doesnt work WIP")
        print("6. Tutorials for Hinduism")
        print("HELP for help and info")
        sub_choice = input("Enter choice number: ").strip()
    else:
        print("Unknown Religion or not Supported.")

        if sub_choice == "1":
            print("Count the beads by typing the bead you are on. this program will use any chant You put in!")
            chant = input("Type your chant: ").strip()
            bead = 0

            print("Type the bead number you are on (1-108), or type 'done' to stop.")

            while bead < 108:
                entry = input("Bead #: ").strip().lower()
                if entry == "done":
                    break
                if entry.isdigit():
                    bead = int(entry)
                    print(f"Bead {bead}/108: {chant}")
                else:
                    print("Please type a number (or 'done').")

            if bead >= 108:
                print("Mala complete! 108 beads done.")

        elif sub_choice == "2":
            print("Hello! Welcome to the books! Because i couldnt store the books in code, i had to find some FREE links!! here are the links:")
            time.sleep(0.5)
            print("Vedas: https://sacred-texts.com/categories/hinduism Gita: https://gitasupersite.iitk.ac.in Brahma Sutra: https://www.gitasupersite.iitk.ac.in/brahmasutra_content?language=dv&field_chapter_value=1&field_quarter_value=1&field_nsutra_value=0 More Books & Epics: https://vedapath.app/en/sacred-texts Archive Hub: https://dharmkshetra.com/pages/e-resources If any links dont work.. tell me! my contacts are in HELP page.")

        elif sub_choice == "3":
            print("Here are the hindu Recourses and tools! most are free.")
            print("Hindupedia: https://hindupedia.com ( Encyclopedia covering philosophy, traditions, worship, and terminology.")
            time.sleep(0.5)
            print("Hindu Online: https://www.hinduonline.co/ (General portal for culture, shastras, scriptures, and articles.)")
            time.sleep(0.5)
            print("Wisdom Library: https://www.wisdomlib.org/hinduism Reference hub for concepts, definitions, and scripture cross-references.")
            time.sleep(0.5)
            print("Vedic Heritage Portal: https://vedicheritage.gov.in/ Government-backed portal focused on Vedic heritage, texts, and audio-visual archives.")
            time.sleep(0.5)
            print("Now for the Holidays!")
            time.sleep(0.2)
            print("Makara Sankranti / Pongal: Jan 15, 2027 -CHANGES")
            print("Vasant Panchami: Feb 11, 2027 -CHANGES")
            print("Maha Shivaratri: Mar 6, 2027 -CHANGES")
            print("Holika Dahan: Mar 21, 2027 -CHANGES")
            print("Holi: Mar 22, 2027 -CHANGES")
            print("Ugadi / Gudi Padwa / Chaitra Navratri begins: Apr 7, 2027 -CHANGES")
            print("Vaisakhi / Solar New Year: Apr 14, 2027 -CHANGES")
            print("Rama Navami: Apr 15, 2027 -CHANGES")
            print("Akshaya Tritiya: May 9, 2027 -CHANGES")
            print("Jagannath Rathyatra: Jul 5, 2027 -CHANGES")
            print("Guru Purnima: Jul 18, 2027 -CHANGES")
            print("Nag Panchami: Aug 6, 2027 -CHANGES")
            print("Raksha Bandhan: Aug 17, 2027 -CHANGES")
            print("Krishna Janmashtami: Aug 25, 2027 -CHANGES")
            print("Ganesh Chaturthi: Sep 4, 2027 -CHANGES")
            print("Sharad Navratri begins: Sep 30, 2027 -CHANGES")
            print("Dussehra / Vijayadashami: Oct 9, 2027 -CHANGES")
            print("Karwa Chauth: Oct 18, 2027 -CHANGES")
            print("Dhanteras: Oct 27, 2027 -CHANGES")
            print("Choti Diwali / Narak Chaturdashi: Oct 28, 2027 -CHANGES")
            print("Diwali / Lakshmi Puja: Oct 29, 2027 -CHANGES")
            print("Govardhan Puja: Oct 30, 2027 -CHANGES")
            print("Bhai Dooj: Oct 31, 2027 -CHANGES")
            print("Chhath Puja: Nov 4, 2027 -CHANGES")

        elif sub_choice == "4":
            print("Welcome to the Digital Temple! Remember to wash hands & face before entering!")
            time.sleep(0.5)
            print("Choose what you want to offer:")
            print("1. Light a diya")
            print("2. Ring the temple bell")
            print("3. Offer a flower")
            print("4. Offer a prayer")
            print("5. Leave the temple")
            temple_choice = input("Enter choice number: ").strip()

            while temple_choice != "5":
                if temple_choice == "1":
                    print("*the diya flickers to life* the room feels warmer already.")
                elif temple_choice == "2":
                    print("*DONG* the bell echoes through the temple.")
                elif temple_choice == "3":
                    print("You place a flower at the feet of the deity.")
                elif temple_choice == "4":
                    prayer = input("Type your prayer: ").strip()
                    print("Your prayer has been offered:", prayer)
                else:
                    print("Please pick a number from 1 to 5.")

                time.sleep(0.5)
                temple_choice = input("Enter choice number: ").strip()

            print("Om Shanti! Thank you for visiting the Digital Temple :p")

        elif sub_choice == "5":
            print("uuu sorry.. this doesnt work in the Python version! will come eventually!")

        elif sub_choice == "6":
            print("Hello! Select which entry you would like to learn about!")
            print("1. Prayers!")
            print("2. Offerings!")
            print("3. Gods!")
            print("New tutorials soon!")
            tutorial_choice = input("Say the number to pick: ").strip()

            if tutorial_choice == "1":
                print("Hello! These are the most used prayers in Hinduism.")
                time.sleep(0.5)
                print("Some hindus pray every day and every night, but you can pray anytime or none at all!")
                print("Some common prayers are:")
                time.sleep(0.2)
                print("=== HINDU PRAYERS & MANTRAS ===")
                print("1. Shanti Mantra (Peace): Om Sahana Vavatu, Sahana Bhunaktu, Sahavirjam Karavavahai... Om Shanti Shanti Shantih.")
                time.sleep(0.2)
                print("   Meaning: May we be protected and nourished together, work with strength, and find peace.")
                time.sleep(0.2)
                print("2. Gayatri Mantra (Wisdom): Om Bhur Bhuvah Svah, Tat Savitur Varenyam, Bhargo Devasya Dhimahi...")
                time.sleep(0.2)
                print("   Meaning: Meditation on the radiant light that inspires clear understanding.")
                time.sleep(0.2)
                print("3. Mahamrityunjaya Mantra (Healing/Strength): Om Tryambakam Yajamahe Sugandhim Pushtivardhanam...")
                time.sleep(0.2)
                print("   Meaning: A prayer for inner strength, resilience, and freedom from fear.")
                time.sleep(0.2)
                print("4. Vakratunda Mahakaya (Before starting a task): Vakratunda Mahakaya Suryakoti Samaprabha...")
                time.sleep(0.2)
                print("   Meaning: Salutations to Lord Ganesha for removing obstacles at the start of a journey.")
                time.sleep(0.2)
                print("5. Asato Ma Sadgamaya (Guidance): Asato Ma Sadgamaya, Tamaso Ma Jyotirgamaya, Mrityor Ma Amritam Gamaya.")
                time.sleep(0.2)
                print("   Meaning: Lead me from untruth to truth, darkness to light, and mortality to timelessness.")

            elif tutorial_choice == "2":
                print("haii! here are the offerings that gods like, and ima be real with you... (almost) Anything!")
                print("Even the lord Krishna Said in the Gita: Even if you offer me a Leaf, a Wildflower, or even a glass of water with Devotion, it will be as valuable as gold to me (not what he said WORD FOR WORD.. but!! basically.) The foods you should avoid giving him are Garlic, Onion, Beef, and Pepper. Because they are Tasamic. (Heavy & Dulling.) even a THOUGHT (mental puja) counts! but you cant offer blood or sexual acts i dont think so..")

            elif tutorial_choice == "3":
                print("=== MAJOR HINDU DEITIES ===")
                time.sleep(0.2)
                print("Note: Many Hindus see these deities as different forms of one Supreme Reality (Brahman).")
                time.sleep(0.3)
                print("\n-- The Trimurti (Cosmic Cycle) --")
                print("1. Brahma: The Creator — associated with wisdom, the Vedas, and creation.")
                time.sleep(0.2)
                print("2. Vishnu: The Preserver — maintains harmony and balance (avatars include Rama & Krishna).")
                time.sleep(0.2)
                print("3. Shiva: The Transformer — clears away what's outdated so new life/growth can begin.")
                time.sleep(0.3)
                print("\n-- Other Widely Worshipped Deities --")
                print("4. Devi / Shakti (Durga, Lakshmi, Saraswati, Kali): The Divine Feminine — strength, wealth, wisdom, and protection.")
                time.sleep(0.2)
                print("5. Ganesha: The Remover of Obstacles — prayed to before starting new journeys or projects.")
                time.sleep(0.2)
                print("6. Hanuman: Symbol of devotion, courage, and selfless strength.")

            else:
                print("Pick 1, 2, or 3 next time!")

# =======================================                           DIGITAL PRAYERS
                              #{ALPHA}
# Changelog:
# ALPHA VERSION 0.1, added HINDUISM religion. Wed, Dec 30th. thank you Lord Ganesha for giving me this oppurtunity.. also added Mala! and other things i hope.
#ALPHA VERSION 0.1.1 Fixed Hinduism bugs.. and finished the hindu section! BTW, the formatting of updates worke like this: 0.0.x is an update to a religion or a minor bug fix or a typo. 0.x.0 is a new religion or Revamp of a religion and x.0.0 is the games RELEASE or a MAJOR update. btw if this game/app ever gets past version 10.9.9 i will reset it to ¹1.0 and 5he number changes based on how many resets there are. and if it ev3r gets past ¹⁰1.0 then the game is probably dead by then or ive gone crazy. im not planning for that unless i get VERY close