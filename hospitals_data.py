"""
Hospital Database for AI Disease Predictor
Contains comprehensive hospital information for major Indian cities
"""

# Complete hospital database with addresses for all major Indian cities
HOSPITALS_DATABASE = {
    # Tier 1 Cities
    "mumbai": [
        ("Apollo Hospital", "Plot No. 13, Off Western Express Highway, Santacruz East, Mumbai - 400055"),
        ("Fortis Hospital", "Mulund Goregaon Link Road, Mulund West, Mumbai - 400080"),
        ("Lilavati Hospital", "A-791, Bandra Reclamation, Bandra West, Mumbai - 400050"),
        ("Kokilaben Hospital", "Rao Saheb Achutrao Patwardhan Marg, Four Bungalows, Andheri West, Mumbai - 400053"),
        ("Tata Memorial Hospital", "E Borges Road, Parel, Mumbai - 400012"),
        ("Jaslok Hospital", "15, Dr. G. Deshmukh Marg, Pedder Road, Mumbai - 400026"),
        ("Saifee Hospital", "Charni Road, Mumbai - 400004"),
        ("Nanavati Hospital", "Swami Vivekanand Road, Vile Parle West, Mumbai - 400056"),
        ("SL Raheja Hospital", "Raheja Rugnalaya Marg, Mahim West, Mumbai - 400016"),
        ("Breach Candy Hospital", "60 Bhulabhai Desai Road, Breach Candy, Mumbai - 400026"),
        ("Wockhardt Hospital", "90 Veer Savarkar Marg, Mumbai - 400011"),
        ("Hinduja Hospital", "Veer Savarkar Marg, Mahim West, Mumbai - 400016")
    ],
    
    "delhi": [
        ("AIIMS", "Ansari Nagar, New Delhi - 110029"),
        ("Apollo Hospital", "Mathura Road, Sarita Vihar, New Delhi - 110076"),
        ("Max Hospital", "Saket, New Delhi - 110017"),
        ("Fortis Hospital", "Shalimar Bagh, New Delhi - 110088"),
        ("Medanta Hospital", "CH Baktawar Singh Rd, Medicity, Islampur, Gurugram, Haryana"),
        ("BLK Hospital", "Pusa Road, New Delhi - 110005"),
        ("Apollo Spectra", "C-16, Lajpat Nagar III, New Delhi - 110024"),
        ("Indraprastha Apollo", "Sarita Vihar, Delhi Mathura Rd, New Delhi - 110076"),
        ("Sir Ganga Ram Hospital", "Sir Ganga Ram Hospital Marg, New Delhi - 110060"),
        ("Safdarjung Hospital", "Aurobindo Marg, Ansari Nagar, New Delhi - 110029"),
        ("Ram Manohar Lohia Hospital", "Baba Kharak Singh Marg, New Delhi - 110001"),
        ("Sanjay Gandhi Hospital", "Mangolpuri, Delhi - 110083"),
        ("Lok Nayak Hospital", "Jawahar Lal Nehru Marg, New Delhi - 110002"),
        ("GTB Hospital", "Dilshad Garden, Delhi - 110095")
    ],
    
    "bangalore": [
        ("Apollo Hospital", "154/11, Bannerghatta Road, Bangalore - 560076"),
        ("Fortis Hospital", "154/9, Bannerghatta Road, Bangalore - 560076"),
        ("Manipal Hospital", "98, HAL Airport Road, Bangalore - 560017"),
        ("Narayana Health", "258/A, Bommasandra Industrial Area, Bangalore - 560099"),
        ("Columbia Asia Hospital", "Vittal Mallya Road, Bangalore - 560001"),
        ("BGS Gleneagles Hospital", "67, Uttarahalli Main Road, Kengeri, Bangalore - 560060"),
        ("St. John's Hospital", "Sarjapur Road, Koramangala, Bangalore - 560034"),
        ("Baptist Hospital", "Bellary Road, Hebbal, Bangalore - 560024"),
        ("Cloudnine Hospital", "Old Airport Road, Kodihalli, Bangalore - 560017"),
        ("Nimhans", "Hosur Road, Bangalore - 560029"),
        ("St. Philomena's Hospital", "Vasanthnagar, Bangalore - 560052"),
        ("Bowring Hospital", "City Market, Bangalore - 560002"),
        ("Sakra World Hospital", "Devarabeesanahalli, Bangalore - 560103"),
        ("Mazumdar Shaw Medical Center", "Bommanahalli, Bangalore - 560068")
    ],
    
    "chennai": [
        ("Apollo Hospital", "21, Greams Lane, Off Greams Road, Chennai - 600006"),
        ("Fortis Hospital", "154-A, Velachery Main Road, Chennai - 600042"),
        ("MIOT Hospital", "4/112, Mount Poonamallee Road, Chennai - 600089"),
        ("Global Hospitals", "439, Cheran Nagar, Perumbakkam, Chennai - 600100"),
        ("Apollo Spectra", "No. 64, Vanagaram - Ambattur Road, Chennai - 600095"),
        ("Stanley Medical College", "Old Washermenpet, Chennai - 600001"),
        ("SRM Hospital", "No. 1, Jawaharlal Nehru Salai, Vadapalani, Chennai - 600026"),
        ("Kauvery Hospital", "199, Luz Church Road, Mylapore, Chennai - 600004"),
        ("Sri Ramachandra Hospital", "Porur, Chennai - 600116"),
        ("Madras Medical College", "E.V.R. Periyar Salai, Chennai - 600003"),
        ("Government General Hospital", "Park Town, Chennai - 600003"),
        ("Gleneagles Global Hospital", "439, Poonamallee High Road, Perumbakkam, Chennai - 600100")
    ],
    
    "kolkata": [
        ("Apollo Hospital", "58, Canal Circular Road, Kolkata - 700054"),
        ("Fortis Hospital", "730, Anandapur, Kolkata - 700107"),
        ("AMRI Hospital", "58, Canal Circular Road, Kolkata - 700054"),
        ("Peerless Hospital", "360, Panchasayar, Kolkata - 700094"),
        ("SSKM Hospital", "A.J.C. Bose Road, Kolkata - 700020"),
        ("Ruby General Hospital", "Panchasayar, Kolkata - 700094"),
        ("CMRI", "Gol Park, Kolkata - 700019"),
        ("Belle Vue Clinic", "9, Loudon Street, Kolkata - 700017"),
        ("Medica Superspecialty", "Mukundapur, Kolkata - 700099"),
        ("Calcutta National Medical", "DIAMOND HARBOUR RD, Kolkata - 700043"),
        ("Calcutta Medical Research Institute", "7/2, Diamond Harbour Road, Kolkata - 700027"),
        ("Apollo Gleneagles", "58, Canal Circular Road, Kolkata - 700054")
    ],
    
    "hyderabad": [
        ("Apollo Hospital", "Road No. 72, Jubilee Hills, Hyderabad - 500033"),
        ("Fortis Hospital", "Road No. 3, Banjara Hills, Hyderabad - 500034"),
        ("Continental Hospital", "Plot No. 3, Road No. 2, IT & Financial District, Hyderabad - 500032"),
        ("KIMS Hospital", "1-8-31/1, Minister Road, Secunderabad - 500003"),
        ("Yashoda Hospital", "Somajiguda, Hyderabad - 500082"),
        ("CARE Hospital", "Road No. 1, Banjara Hills, Hyderabad - 500034"),
        ("Nizam's Institute of Medical Sciences", "Punjagutta, Hyderabad - 500082"),
        ("L.V. Prasad Eye Institute", "Road No. 2, Banjara Hills, Hyderabad - 500034"),
        ("Rainbow Children's Hospital", "Road No 10, Banjara Hills, Hyderabad - 500034"),
        ("Mediciti Hospital", "Rajiv Rahadari, Medchal, Hyderabad - 501401"),
        ("KIMS Secunderabad", "Minister Road, Secunderabad - 500003"),
        ("Aster Prime Hospital", "Plot No. 2, A1, Miyapur, Hyderabad - 500049")
    ],
    
    "pune": [
        ("Apollo Hospital", "Plot No. 1A, Sector 26, Pradhikaran, Nigdi, Pune - 411044"),
        ("Sahyadri Hospital", "Kothrud, Pune - 411038"),
        ("Ruby Hall Clinic", "40, Sassoon Road, Pune - 411001"),
        ("Aditya Birla Hospital", "Plot No. 94, Chinchwadgaon, Pune - 411033"),
        ("Jehangir Hospital", "32 Sassoon Road, Pune - 411001"),
        ("Inlaks Budhrani Hospital", "Survey No. 36, Aundh, Pune - 411007"),
        ("D.Y. Patil Hospital", "Pimpri, Pune - 411018"),
        ("IACR Cancer Hospital", "Survey No. 12, Haveli, Pune - 411045"),
        ("Noble Hospital", "153, Magarpatta City, Hadapsar, Pune - 411028"),
        ("Columbia Asia Hospital", "Survey No. 27, Pimple Saudagar, Pune - 411027")
    ],
    
    "ahmedabad": [
        ("Apollo Hospital", "Ambli Bopal Road, Ahmedabad - 380058"),
        ("Sterling Hospital", "Near Nehru Bridge, Ahmedabad - 380006"),
        ("Zydus Hospital", "Sarkhej Gandhinagar Highway, Ahmedabad - 382481"),
        ("Civil Hospital", "Asarwa, Ahmedabad - 380016"),
        ("Shalby Hospital", "Opp. Karnavati Club, S.G. Road, Ahmedabad - 380052"),
        ("B.J. Medical College", "Asarwa, Ahmedabad - 380016"),
        ("UN Mehta Hospital", "Civic Centre, Ahmedabad - 380008"),
        ("KD Hospital", "Sarkhej Gandhinagar Highway, Ahmedabad - 382481"),
        ("SAL Hospital", "Drive-in Road, Ahmedabad - 380054"),
        ("Civil Hospital Asarwa", "Asarwa, Ahmedabad - 380016")
    ],
    
    # Tier 2 Cities
    "jaipur": [
        ("Apollo Hospital", "Malviya Nagar, Jaipur - 302017"),
        ("Fortis Hospital", "B2-B3, Mahavir Marg, Malviya Nagar, Jaipur - 302017"),
        ("Sawai Man Singh Hospital", "SMS Hospital Road, Jaipur - 302004"),
        ("Santokba Durlabhji Hospital", "Bhawani Singh Marg, Jaipur - 302015"),
        ("Mahatma Gandhi Medical Hospital", "Sitapura Industrial Area, Jaipur - 302022"),
        ("Narayana Hrudayalaya", "Govind Marg, Malviya Nagar, Jaipur - 302017"),
        ("Fortis Escorts Hospital", "Jawahar Lal Nehru Marg, Jaipur - 302017"),
        ("Bhagwan Mahaveer Cancer Hospital", "Sitapura, Jaipur - 302022")
    ],
    
    "surat": [
        ("Apollo Hospital", "Dabholi Main Road, Surat - 395004"),
        ("SIM Hospital", "Ring Road, Surat - 395003"),
        ("New Civil Hospital", "University Road, Surat - 395002"),
        ("Surat General Hospital", "Rander Road, Surat - 395009"),
        ("Sarvoday Hospital", "Athwagate, Surat - 395001"),
        ("Ashwini Hospital", "Adajan, Surat - 395009"),
        ("CIMS Hospital", "Bhatar Road, Surat - 395001"),
        ("Vallabhbhai Patel Chest Institute", "Katargam, Surat - 395004")
    ],
    
    "lucknow": [
        ("Apollo Hospital", "Faizabad Road, Lucknow - 226016"),
        ("King George's Medical University", "Chowk, Lucknow - 226003"),
        ("CIMS Hospital", "Telibagh, Lucknow - 226025"),
        ("Balrampur Hospital", "Golaganj, Lucknow - 226018"),
        ("Sahara Hospital", "Viraj Khand, Lucknow - 226010"),
        ("Medanta Hospital", "Kaiserbagh, Lucknow - 226018"),
        ("Balaji Hospital", "Gomti Nagar, Lucknow - 226010"),
        ("Baba Raghav Das Medical College", "Bahraich Road, Gorakhpur, Uttar Pradesh")
    ],
    
    "nagpur": [
        ("Apollo Hospital", "Wardha Road, Nagpur - 440025"),
        ("Seven Star Hospital", "Civil Lines, Nagpur - 440001"),
        ("Krishna Hospital", "Jaripatka, Nagpur - 440014"),
        ("Orange City Hospital", "Ring Road, Nagpur - 440001"),
        ("Wockhardt Hospital", "North Ambazari Road, Nagpur - 440033"),
        ("Dinshaw Petit Hospital", "Central Avenue, Nagpur - 440008"),
        ("Care Hospital", "Vasudev Nagar, Nagpur - 440034")
    ],
    
    "indore": [
        ("Apollo Hospital", "MR-10, Vijay Nagar, Indore - 452010"),
        ("CHL Hospital", "AB Road, Indore - 452010"),
        ("Saifee Hospital", "Mhow Naka, Indore - 452001"),
        ("Bombay Hospital", "Super Corridor, Indore - 452010"),
        ("MYH Hospital", "A.B. Road, Indore - 452001"),
        ("LIFE Hospital", "AB Road, Indore - 452010"),
        ("Choithram Hospital", "Manik Bagh Road, Indore - 452014")
    ],
    
    "chandigarh": [
        ("PGIMER", "Sector 12, Chandigarh - 160012"),
        ("GMCH", "Sector 32, Chandigarh - 160030"),
        ("Fortis Hospital", "Sector 44, Chandigarh - 160047"),
        ("Apollo Hospital", "Sector 38, Chandigarh - 160036"),
        ("Max Hospital", "Sector 8, Panchkula, Haryana - 134109"),
        ("Paras Hospital", "Sector 71, Mohali - 160071")
    ],
    
    # Additional Tier 2 & 3 Cities
    "coimbatore": [
        ("Apollo Hospital", "Lakshmi Mills Junction, Coimbatore - 641042"),
        ("PSG Hospital", "Peelamedu, Coimbatore - 641004"),
        ("KMCH Hospital", "Kounder Street, Coimbatore - 641002"),
        ("Kovai Medical Center", "Avinashi Road, Coimbatore - 641014"),
        ("Ramakrishna Hospital", "New Siddhapudur, Coimbatore - 641044")
    ],
    
    "vadodara": [
        ("Apollo Hospital", "Gorwa, Vadodara - 390016"),
        ("SSG Hospital", "Fatehgunj, Vadodara - 390002"),
        ("Sayaji General Hospital", "Fatehgunj, Vadodara - 390002"),
        ("Shree Krishna Hospital", "Karamsad, Anand - 388325"),
        ("Parshwa Hospital", "Sama Road, Vadodara - 390008")
    ],
    
    "raipur": [
        ("Apollo Hospital", "G.E. Road, Raipur - 492001"),
        ("Dr. Bhimrao Ambedkar Memorial Hospital", "Raipur - 492001"),
        ("Ramakrishna CARE Hospital", "Telibandha, Raipur - 492001"),
        ("AIIMS Raipur", "Gariyaband, Raipur - 493661")
    ],
    
    "kanpur": [
        ("Apollo Hospital", "Cantonment, Kanpur - 208004"),
        ("Lajpat Rai Hospital", "Civil Lines, Kanpur - 208001"),
        ("GSVM Medical College", "Swaroop Nagar, Kanpur - 208002"),
        ("KIDNEY HOSPITAL", "Civil Lines, Kanpur - 208001")
    ],
    
    "bhopal": [
        ("Apollo Hospital", "Karond, Bhopal - 462038"),
        ("Chirayu Hospital", "Hoshangabad Road, Bhopal - 462011"),
        ("AIIMS Bhopal", "Saket Nagar, Bhopal - 462020"),
        ("Bansal Hospital", "Arera Colony, Bhopal - 462016")
    ],
    
    "guwahati": [
        ("Apollo Hospital", "Six Mile, Guwahati - 781022"),
        ("Guwahati Medical College", "Bhangagarh, Guwahati - 781032"),
        ("GNRC Hospital", "Bhangagarh, Guwahati - 781005"),
        ("Downtown Hospital", "Six Mile, Guwahati - 781022")
    ],
    
    "visakhapatnam": [
        ("Apollo Hospital", "Durganagar, Visakhapatnam - 530005"),
        ("KGH Visakhapatnam", "Gajuwaka, Visakhapatnam - 530026"),
        ("NRI Hospital", "Tatipaka, Visakhapatnam - 530005"),
        ("Queen's NRI Hospital", "Siripuram, Visakhapatnam - 530003")
    ],
    
    "patna": [
        ("Apollo Hospital", "Baidyanath Marg, Patna - 800001"),
        ("AIIMS Patna", "Phulwari Sharif, Patna - 801507"),
        ("Paras Hospital", "Bailey Road, Patna - 800014"),
        ("PMCH Patna", "Ashok Rajpath, Patna - 800004")
    ],
    
    "ludhiana": [
        ("Apollo Hospital", "Dugri Road, Ludhiana - 141001"),
        ("DMC Hospital", "Civil Lines, Ludhiana - 141001"),
        ("Fortis Hospital", "Pakhowal Road, Ludhiana - 141001"),
        ("Dayanand Medical College", "Tagore Nagar, Ludhiana - 141001")
    ],
    
    "agra": [
        ("Apollo Hospital", "VIP Road, Agra - 282002"),
        ("SN Medical College", "M.G. Road, Agra - 282003"),
        ("Sarojini Devi Eye Hospital", "Mahatma Gandhi Road, Agra - 282004")
    ]
}

def get_hospitals_for_city(city_name):
    """Get hospitals for a given city name"""
    city_lower = city_name.lower().strip()
    return HOSPITALS_DATABASE.get(city_lower, [])

def get_all_cities():
    """Get list of all supported cities"""
    return list(HOSPITALS_DATABASE.keys())

