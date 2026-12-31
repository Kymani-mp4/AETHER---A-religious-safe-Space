#religion definitions-----------------------------------------------
def christianity_menu():
    print("Christianity Chosen! pick what you want by typing the numbers!")
import time
#made by kymani-mp4 on PO- i mean github..
while True:
    print("Hello, Welcome to Digital Prayers ALPHA 0.1.3")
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
        sub_choice = input("Enter choice number: ").strip()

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
            print("Holi: Mar 22, 2027 -CHANGES")#hehe67
            print("Ugadi / Gudi Padwa / Chaitra Navratri begins: Apr 7, 2027 -CHANGES")
            print("Vaisakhi / Solar New Year: Apr 14, 2027 -CHANGES") #hehe 69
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
#CHRISTIANITY==========================
    elif "christ" in choice:
        christianity_menu()
        print("1. Orthodox")
        print("2. Catholic")
        print("3. Protestant")
        print("If your Denomination isn't here, ask me or click the closest one!")
        uwu_choice = input("Choose your Denomination!: ").strip()
        #making the other two options later only orthodox is here rn
        if uwu_choice == "1":
            time.sleep(0.5)
            print("Orthodoxy chosen! Christos Anesti!")
            print("1. Prayer Rope")
            print("2. Holy Bible")
            print("3. Tutorial")
            print("4. Chatrooms dont work WIP")
            print("5. Resources")
            menu_choice = input("Choose whatchu want! ").strip()

            if uwu_choice == "1":
                print("Count the ropes by counting what rope you are on!!")
                chant = input("Type your Prayer!: ").strip()
                bead = 0

                print("Type the bead number you are on (1-500), or type 'done' to stop. (You can stop at any rope i think, 500 is just the biggest ones)")

                while bead < 500:
                    entry = input("Bead #: ").strip().lower()
                    if entry == "done":
                        break
                    if entry.isdigit():
                        bead = int(entry)
                        print(f"Bead {bead}/500: {chant}")
                    else:
                        print("Please type a number (or 'done').")

                if bead >= 500:
                    print("Prayer complete! 500 ropes done.")

            elif menu_choice == "2":
                print("Hii! i couldnt put the entire bible in this script sadly.. so heres how! and some links: 1. Go to your local church and ask 2. download the Bible app in google Play (or app store) 3. orthodoxbibleonline.com")
            
            elif menu_choice == "5":
                print("=== ORTHODOX CHRISTIAN RESOURCES (MOSTLY FREE) ===")
                time.sleep(0.2)
                print("Orthodox Church in America (OCA): https://www.oca.org (Feasts, lives of saints, daily readings, and parish directory.)")
                time.sleep(0.3)
                print("GoArch (Greek Orthodox Archdiocese): https://www.goarch.org (Liturgical texts, prayer guides, and calendar info.)")
                time.sleep(0.3)
                print("Ancient Faith Ministries: https://www.ancientfaith.com (Podcasts, articles, and daily devotionals.)")
                time.sleep(0.3)
                print("Orthodox Wiki: https://orthodoxwiki.org (Community reference for terms, history, and traditions.)")
                time.sleep(0.3)
                print("Note: If any link is down or outdated, check your local parish or flag it in the HELP page.")
            elif menu_choice == "4":
                print("uu doesnt work rn in python sorry!")


            elif menu_choice == "3":
                print("Hello, pick the Tutorial and/or Thing you wanna learn.")
                print("1. Trinity")
                print("2. Prayers (with How to Pray!)")
                print("3. The 7 Deadly Sins & the 7 Heavenly Virtues.")
                print("4. The Holidays.")
                tutorial_choice = input("Pick a number: ").strip()

                if tutorial_choice == "1":
                    print("Unlike what some may think, Christianity is a Monotheistic Religion.")
                    time.sleep(0.5)
                    print("There are 3 Parts to the trinity, the Father, the Son, and the Holy Spirit.")
                    time.sleep(0.2)
                    print("They are all the same God, in three distinct Persons.")

                elif tutorial_choice == "2":
                    print("=== HOW TO PRAY (GENERAL BASICS) ===")
                    print("1. Find a quiet spot (standing, sitting, or kneeling — Orthodox tradition often stands facing east).")
                    print("2. Many Orthodox Christians begin with the Sign of the Cross (right hand: forehead, chest, right shoulder, left shoulder).")
                    print("3. Speak slowly and sincerely — you can read a written prayer, repeat a short one like the Jesus Prayer, or just talk honestly from the heart.")
                    print("4. End with 'Amen' (meaning 'so be it' / 'truly').")
                    print("====================================")
                    time.sleep(0.5)

                    print("The Lord's Prayer (Our Father): Model prayer Jesus taught for worship, daily provision, forgiveness, and protection")
                    time.sleep(0.1)
                    print("Hail Mary: Catholic/Marian prayer asking Mary to intercede with God now and at death")
                    time.sleep(0.1)
                    print("Glory Be (Doxology): Short praise honoring the Trinity (Father, Son, and Holy Spirit)")
                    time.sleep(0.1)
                    print("Apostles' Creed: Statement of core Christian beliefs, often prayed as a confession of faith")
                    time.sleep(0.1)
                    print("Nicene Creed: Expanded liturgical confession of faith used in major services")
                    time.sleep(0.1)
                    print("Act of Contrition: Prayer of sorrow for sin and resolve to amend one's life")
                    time.sleep(0.1)
                    print("Serenity Prayer: Request for acceptance of what cannot be changed, courage to act, and wisdom to tell them apart")
                    time.sleep(0.1)
                    print("Jesus Prayer: Short Orthodox/contemplative plea for mercy ('Lord Jesus Christ, have mercy on me')")
                    time.sleep(0.1)
                    print("Grace / Mealtime Blessing: Thanksgiving for food and fellowship before or after eating")
                    time.sleep(0.1)
                    print("Examen: Reflective evening review of where God was present in your day")
                    time.sleep(0.1)
                    print("Lectio Divina: Meditative scripture reading for listening, reflection, response, and rest")
                    time.sleep(0.1)
                    print("Compline / Night Prayer: End-of-day liturgy for peace, confession, and safe sleep")
                    time.sleep(0.1)
                    print("Litany: Call-and-response petition for mercy, guidance, healing, or the church")
                    time.sleep(0.1)
                    print("Lament: Raw, honest crying out to God in grief, injustice, or confusion")
                    time.sleep(0.1)
                    print("Intercessory Prayer: Pleading on behalf of other people, communities, or leaders")
                    time.sleep(0.1)
                    print("Angelus: Traditional devotion recalling the Annunciation and Incarnation")
                    time.sleep(0.1)
                    print("Regina Caeli: Easter-season Marian prayer of joy for the Resurrection")
                    time.sleep(0.1)
                    print("Memorare: Urgent plea to Mary for protection and patronage")
                    time.sleep(0.1)
                    print("Magnificat: Canticle of praise thanking God for lifting the humble")
                    time.sleep(0.1)
                    print("Nunc Dimittis: Song of peace and readiness to depart in faith")
                    time.sleep(0.1)
                    print("Te Deum: Ancient hymn of praise and thanksgiving")
                    time.sleep(0.1)
                    print("Kyrie Eleison: Short cry for mercy ('Lord, have mercy')")
                    time.sleep(0.1)
                    print("Trisagion: Thrice-holy chant praising God's holiness and mercy")
                    time.sleep(0.1)
                    print("Collect: Concise liturgical prayer gathering the theme of a service")
                    time.sleep(0.1)
                    print("Confession of Sin: Admission of wrongdoing and request for pardon")
                    time.sleep(0.1)
                    print("Benediction: Blessing sending believers out with grace and peace")
                    time.sleep(0.1)
                    print("Breath Prayer: Ultra-short repeating petition synced to inhaling and exhaling")
                    time.sleep(0.1)
                    print("Rosary Mysteries: Meditative bead-guided reflection on Christ's life and salvation")
                    time.sleep(0.1)
                    print("Stations of the Cross: Devotional walk/meditation through Jesus's Passion")
                    time.sleep(0.1)
                    print("Prayer of St. Francis: Request to be an instrument of peace, love, and pardon")

                elif tutorial_choice == "3":
                    print("The Seven Deadly Sins:")
                    print("Greed")
                    print("Pride")
                    print("Wrath")
                    print("Sloth")
                    print("Envy")
                    print("Lust")
                    print("Gluttony")
                    time.sleep(0.5)
                    print("The Seven Heavenly Virtues:")
                    print("Charity")
                    print("Chastity")
                    print("Kindness")
                    print("Temperance")
                    print("Patience")
                    print("Diligence")
                    print("Humility")

                elif tutorial_choice == "4":
                    print("=== MAJOR ORTHODOX CHRISTIAN HOLIDAYS (2027) ===")
                    print("(Fixed feasts use the Revised Julian calendar; Old Calendar churches celebrate 13 days later.)")
                    time.sleep(0.2)
                    print("Theophany / Epiphany: Jan 6, 2027")
                    print("Presentation of the Lord: Feb 2, 2027")
                    print("Clean Monday (Great Lent begins): Mar 15, 2027 -CHANGES")
                    print("Annunciation: Mar 25, 2027")
                    print("Palm Sunday: Apr 25, 2027 -CHANGES")
                    print("Great and Holy Friday: Apr 30, 2027 -CHANGES")
                    print("Pascha (Orthodox Easter): May 2, 2027 -CHANGES")
                    print("Ascension of the Lord: Jun 10, 2027")


# =======================================                           DIGITAL PRAYERS
                              #{ALPHA}
# Changelog:
# ALPHA VERSION 0.1, added HINDUISM religion. Wed, Dec 30th. thank you Lord Ganesha for giving me this oppurtunity.. also added Mala! and other things i hope.
#ALPHA VERSION 0.1.1 Fixed Hinduism bugs.. and finished the hindu section! BTW, the formatting of updates worke like this: 0.0.x is an update to a religion or a minor bug fix or a typo or a denomination to a religion. 0.x.0 is a new religion or Revamp of a religion and x.0.0 is the games RELEASE or a MAJOR update. btw if this game/app ever gets past version 10.9.9 i will reset it to ¹1.0 and 5he number changes based on how many resets there are. and if it ever gets past ¹⁰1.0 then the game is probably dead by then or ive gone crazy. im not planning for that unless i get VERY close
# ALPHA VERSION 0.1.2 Added ORTHODOXY! and also for the rest of this codes history, there will be definitions in the codes 
# ALPHA VERSION 0.1.3 fixed literally one (yes one) typo