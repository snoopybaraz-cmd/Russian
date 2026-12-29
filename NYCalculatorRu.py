import geonamescache
import math

CityNames = [
"Etc/GMT+12", "Etc/GMT+11", "Pacific/Midway", "Pacific/Niue", "Pacific/Pago_Pago", "Pacific/Samoa", "US/Samoa",
"America/Adak", "America/Atka", "Etc/GMT+10", "HST", "Pacific/Honolulu", "Pacific/Johnston", "Pacific/Rarotonga",
"Pacific/Tahiti", "US/Aleutian", "US/Hawaii", "Pacific/Marquesas", "America/Anchorage", "America/Juneau",
"America/Metlakatla", "America/Nome", "America/Sitka", "America/Yakutat", "Etc/GMT+9", "Pacific/Gambier", "US/Alaska",
"America/Ensenada", "America/Los_Angeles", "America/Santa_Isabel", "America/Tijuana", "America/Vancouver",
"Canada/Pacific", "Etc/GMT+8", "Mexico/BajaNorte", "PST8PDT", "Pacific/Pitcairn", "US/Pacific", "America/Boise",
"America/Cambridge_Bay", "America/Ciudad_Juarez", "America/Creston", "America/Dawson", "America/Dawson_Creek",
"America/Denver", "America/Edmonton", "America/Fort_Nelson", "America/Hermosillo", "America/Inuvik", "America/Mazatlan",
"America/Phoenix", "America/Shiprock", "America/Whitehorse", "America/Yellowknife", "Canada/Mountain", "Canada/Yukon",
"Etc/GMT+7", "MST", "MST7MDT", "Mexico/BajaSur", "Navajo", "US/Arizona", "US/Mountain", "America/Bahia_Banderas",
"America/Belize", "America/Chicago", "America/Chihuahua", "America/Costa_Rica", "America/El_Salvador",
"America/Guatemala", "America/Indiana/Knox", "America/Indiana/Tell_City", "America/Knox_IN", "America/Managua",
"America/Matamoros", "America/Menominee", "America/Merida", "America/Mexico_City", "America/Monterrey",
"America/North_Dakota/Beulah", "America/North_Dakota/Center", "America/North_Dakota/New_Salem", "America/Ojinaga",
"America/Rainy_River", "America/Rankin_Inlet", "America/Regina", "America/Resolute", "America/Swift_Current",
"America/Tegucigalpa", "America/Winnipeg", "CST6CDT", "Canada/Central", "Canada/Saskatchewan", "Etc/GMT+6",
"Mexico/General", "Pacific/Galapagos", "US/Central", "US/Indiana-Starke", "America/Atikokan", "America/Bogota",
"America/Cancun", "America/Cayman", "America/Coral_Harbour", "America/Detroit", "America/Eirunepe",
"America/Fort_Wayne", "America/Grand_Turk", "America/Guayaquil", "America/Havana", "America/Indiana/Indianapolis",
"America/Indiana/Marengo", "America/Indiana/Petersburg", "America/Indiana/Vevay", "America/Indiana/Vincennes",
"America/Indiana/Winamac", "America/Indianapolis", "America/Iqaluit", "America/Jamaica", "America/Kentucky/Louisville",
"America/Kentucky/Monticello", "America/Lima", "America/Louisville", "America/Montreal", "America/Nassau",
"America/New_York", "America/Nipigon", "America/Panama", "America/Pangnirtung", "America/Port-au-Prince",
"America/Porto_Acre", "America/Rio_Branco", "America/Thunder_Bay", "America/Toronto", "Brazil/Acre", "Canada/Eastern",
"Chile/EasterIsland", "Cuba", "EST", "EST5EDT", "Etc/GMT+5", "Jamaica", "Pacific/Easter", "US/East-Indiana",
"US/Eastern", "US/Michigan", "America/Anguilla", "America/Antigua", "America/Aruba", "America/Barbados",
"America/Blanc-Sablon", "America/Boa_Vista", "America/Campo_Grande", "America/Caracas", "America/Cuiaba",
"America/Curacao", "America/Dominica", "America/Glace_Bay", "America/Goose_Bay", "America/Grenada",
"America/Guadeloupe", "America/Guyana", "America/Halifax", "America/Kralendijk", "America/La_Paz",
"America/Lower_Princes", "America/Manaus", "America/Marigot", "America/Martinique", "America/Moncton",
"America/Montserrat", "America/Port_of_Spain", "America/Porto_Velho", "America/Puerto_Rico", "America/Santo_Domingo",
"America/St_Barthelemy", "America/St_Kitts", "America/St_Lucia", "America/St_Thomas", "America/St_Vincent",
"America/Thule", "America/Tortola", "America/Virgin", "Atlantic/Bermuda", "Brazil/West", "Canada/Atlantic", "Etc/GMT+4",
"America/St_Johns", "Canada/Newfoundland", "America/Araguaina", "America/Argentina/Buenos_Aires",
"America/Argentina/Catamarca", "America/Argentina/ComodRivadavia", "America/Argentina/Cordoba",
"America/Argentina/Jujuy", "America/Argentina/La_Rioja", "America/Argentina/Mendoza", "America/Argentina/Rio_Gallegos",
"America/Argentina/Salta", "America/Argentina/San_Juan", "America/Argentina/San_Luis", "America/Argentina/Tucuman",
"America/Argentina/Ushuaia", "America/Asuncion", "America/Bahia", "America/Belem", "America/Buenos_Aires",
"America/Catamarca", "America/Cayenne", "America/Cordoba", "America/Coyhaique", "America/Fortaleza", "America/Jujuy",
"America/Maceio", "America/Mendoza", "America/Miquelon", "America/Montevideo", "America/Paramaribo",
"America/Punta_Arenas", "America/Recife", "America/Rosario", "America/Santarem", "America/Santiago",
"America/Sao_Paulo", "Antarctica/Palmer", "Antarctica/Rothera", "Atlantic/Stanley", "Brazil/East", "Chile/Continental",
"Etc/GMT+3", "America/Godthab", "America/Noronha", "America/Nuuk", "America/Scoresbysund", "Atlantic/South_Georgia",
"Brazil/DeNoronha", "Etc/GMT+2", "Atlantic/Azores", "Atlantic/Cape_Verde", "Etc/GMT+1", "Africa/Abidjan",
"Africa/Accra", "Africa/Bamako", "Africa/Banjul", "Africa/Bissau", "Africa/Conakry", "Africa/Dakar", "Africa/Freetown",
"Africa/Lome", "Africa/Monrovia", "Africa/Nouakchott", "Africa/Ouagadougou", "Africa/Sao_Tome", "Africa/Timbuktu",
"America/Danmarkshavn", "Antarctica/Troll", "Atlantic/Canary", "Atlantic/Faeroe", "Atlantic/Faroe", "Atlantic/Madeira",
"Atlantic/Reykjavik", "Atlantic/St_Helena", "Eire", "Etc/GMT", "Etc/GMT+0", "Etc/GMT-0", "Etc/GMT0", "Etc/Greenwich",
"Etc/UCT", "Etc/UTC", "Etc/Universal", "Etc/Zulu", "Europe/Belfast", "Europe/Dublin", "Europe/Guernsey",
"Europe/Isle_of_Man", "Europe/Jersey", "Europe/Lisbon", "Europe/London", "GB", "GB-Eire", "GMT", "GMT+0", "GMT-0",
"GMT0", "Greenwich", "Iceland", "Portugal", "UCT", "UTC", "Universal", "WET", "Zulu", "Africa/Algiers", "Africa/Bangui",
"Africa/Brazzaville", "Africa/Casablanca", "Africa/Ceuta", "Africa/Douala", "Africa/El_Aaiun", "Africa/Kinshasa",
"Africa/Lagos", "Africa/Libreville", "Africa/Luanda", "Africa/Malabo", "Africa/Ndjamena", "Africa/Niamey",
"Africa/Porto-Novo", "Africa/Tunis", "Arctic/Longyearbyen", "Atlantic/Jan_Mayen", "CET", "Etc/GMT-1",
"Europe/Amsterdam", "Europe/Andorra", "Europe/Belgrade", "Europe/Berlin", "Europe/Bratislava", "Europe/Brussels",
"Europe/Budapest", "Europe/Busingen", "Europe/Copenhagen", "Europe/Gibraltar", "Europe/Ljubljana", "Europe/Luxembourg",
"Europe/Madrid", "Europe/Malta", "Europe/Monaco", "Europe/Oslo", "Europe/Paris", "Europe/Podgorica", "Europe/Prague",
"Europe/Rome", "Europe/San_Marino", "Europe/Sarajevo", "Europe/Skopje", "Europe/Stockholm", "Europe/Tirane",
"Europe/Vaduz", "Europe/Vatican", "Europe/Vienna", "Europe/Warsaw", "Europe/Zagreb", "Europe/Zurich", "MET", "Poland",
"Africa/Blantyre", "Africa/Bujumbura", "Africa/Cairo", "Africa/Gaborone", "Africa/Harare", "Africa/Johannesburg",
"Africa/Juba", "Africa/Khartoum", "Africa/Kigali", "Africa/Lubumbashi", "Africa/Lusaka", "Africa/Maputo",
"Africa/Maseru", "Africa/Mbabane", "Africa/Tripoli", "Africa/Windhoek", "Asia/Beirut", "Asia/Famagusta", "Asia/Gaza",
"Asia/Hebron", "Asia/Jerusalem", "Asia/Nicosia", "Asia/Tel_Aviv", "EET", "Egypt", "Etc/GMT-2", "Europe/Athens",
"Europe/Bucharest", "Europe/Chisinau", "Europe/Helsinki", "Europe/Kaliningrad", "Europe/Kiev", "Europe/Kyiv",
"Europe/Mariehamn", "Europe/Nicosia", "Europe/Riga", "Europe/Sofia", "Europe/Tallinn", "Europe/Tiraspol",
"Europe/Uzhgorod", "Europe/Vilnius", "Europe/Zaporozhye", "Israel", "Libya", "Africa/Addis_Ababa", "Africa/Asmara",
"Africa/Asmera", "Africa/Dar_es_Salaam", "Africa/Djibouti", "Africa/Kampala", "Africa/Mogadishu", "Africa/Nairobi",
"Antarctica/Syowa", "Asia/Aden", "Asia/Amman", "Asia/Baghdad", "Asia/Bahrain", "Asia/Damascus", "Asia/Istanbul",
"Asia/Kuwait", "Asia/Qatar", "Asia/Riyadh", "Etc/GMT-3", "Europe/Istanbul", "Europe/Kirov", "Europe/Minsk",
"Europe/Moscow", "Europe/Simferopol", "Europe/Volgograd", "Indian/Antananarivo", "Indian/Comoro", "Indian/Mayotte",
"Turkey", "W-SU", "Asia/Tehran", "Iran", "Asia/Baku", "Asia/Dubai", "Asia/Muscat", "Asia/Tbilisi", "Asia/Yerevan",
"Etc/GMT-4", "Europe/Astrakhan", "Europe/Samara", "Europe/Saratov", "Europe/Ulyanovsk", "Indian/Mahe",
"Indian/Mauritius", "Indian/Reunion", "Asia/Kabul", "Antarctica/Mawson", "Antarctica/Vostok", "Asia/Almaty",
"Asia/Aqtau", "Asia/Aqtobe", "Asia/Ashgabat", "Asia/Ashkhabad", "Asia/Atyrau", "Asia/Dushanbe", "Asia/Karachi",
"Asia/Oral", "Asia/Qostanay", "Asia/Qyzylorda", "Asia/Samarkand", "Asia/Tashkent", "Asia/Yekaterinburg", "Etc/GMT-5",
"Indian/Kerguelen", "Indian/Maldives", "Asia/Calcutta", "Asia/Colombo", "Asia/Kolkata", "Asia/Kathmandu",
"Asia/Katmandu", "Asia/Bishkek", "Asia/Dacca", "Asia/Dhaka", "Asia/Kashgar", "Asia/Omsk", "Asia/Thimbu", "Asia/Thimphu",
"Asia/Urumqi", "Etc/GMT-6", "Indian/Chagos", "Asia/Rangoon", "Asia/Yangon", "Indian/Cocos", "Antarctica/Davis",
"Asia/Bangkok", "Asia/Barnaul", "Asia/Ho_Chi_Minh", "Asia/Hovd", "Asia/Jakarta", "Asia/Krasnoyarsk",
"Asia/Novokuznetsk", "Asia/Novosibirsk", "Asia/Phnom_Penh", "Asia/Pontianak", "Asia/Saigon", "Asia/Tomsk",
"Asia/Vientiane", "Etc/GMT-7", "Indian/Christmas", "Antarctica/Casey", "Asia/Brunei", "Asia/Choibalsan",
"Asia/Chongqing", "Asia/Chungking", "Asia/Harbin", "Asia/Hong_Kong", "Asia/Irkutsk", "Asia/Kuala_Lumpur",
"Asia/Kuching", "Asia/Macao", "Asia/Macau", "Asia/Makassar", "Asia/Manila", "Asia/Shanghai", "Asia/Singapore",
"Asia/Taipei", "Asia/Ujung_Pandang", "Asia/Ulaanbaatar", "Asia/Ulan_Bator", "Australia/Perth", "Australia/West",
"Etc/GMT-8", "Hongkong", "PRC", "ROC", "Singapore", "Australia/Eucla", "Asia/Chita", "Asia/Dili", "Asia/Jayapura",
"Asia/Khandyga", "Asia/Pyongyang", "Asia/Seoul", "Asia/Tokyo", "Asia/Yakutsk", "Etc/GMT-9", "Japan", "Pacific/Palau",
"ROK", "Australia/Darwin", "Australia/North", "Antarctica/DumontDUrville", "Asia/Ust-Nera", "Asia/Vladivostok",
"Australia/Brisbane", "Australia/Lindeman", "Australia/Queensland", "Etc/GMT-10", "Pacific/Chuuk", "Pacific/Guam",
"Pacific/Port_Moresby", "Pacific/Saipan", "Pacific/Truk", "Pacific/Yap", "Australia/Adelaide", "Australia/Broken_Hill",
"Australia/South", "Australia/Yancowinna", "Antarctica/Macquarie", "Asia/Magadan", "Asia/Sakhalin",
"Asia/Srednekolymsk", "Australia/ACT", "Australia/Canberra", "Australia/Currie", "Australia/Hobart", "Australia/LHI",
"Australia/Lord_Howe", "Australia/Melbourne", "Australia/NSW", "Australia/Sydney", "Australia/Tasmania",
"Australia/Victoria", "Etc/GMT-11", "Pacific/Bougainville", "Pacific/Efate", "Pacific/Guadalcanal", "Pacific/Kosrae",
"Pacific/Noumea", "Pacific/Pohnpei", "Pacific/Ponape", "Asia/Anadyr", "Asia/Kamchatka", "Etc/GMT-12", "Kwajalein",
"Pacific/Fiji", "Pacific/Funafuti", "Pacific/Kwajalein", "Pacific/Majuro", "Pacific/Nauru", "Pacific/Norfolk",
"Pacific/Tarawa", "Pacific/Wake", "Pacific/Wallis", "Antarctica/McMurdo", "Antarctica/South_Pole", "Etc/GMT-13", "NZ",
"Pacific/Apia", "Pacific/Auckland", "Pacific/Enderbury", "Pacific/Fakaofo", "Pacific/Kanton", "Pacific/Tongatapu",
"NZ-CHAT", "Pacific/Chatham", "Etc/GMT-14", "Pacific/Kiritimati"
    ]

ZoneChange = [
0, 1, 7, 17, 18, 27, 38, 63, 98, 145, 186, 188, 229, 236, 239, 292, 345, 389, 419, 421, 434, 435, 454, 457,
459, 469, 472, 488, 515, 516, 528, 530, 543, 547, 570, 583, 593, 595
]

Zones = [
-12, - 11, -10, -9.5, -9, -8, -7, -6, -5, -4, -3.5, -3, -2, -1, 0, 1, 2, 3, 3.5, 4, 4.5, 5, 5.5, 5.75,
6, 6.5, 7, 8, 8.75, 9, 9.5, 10, 10.5, 11, 12, 13, 13.75, 14
    ]

def convert (utc): # convert definition
  hour = str(math.floor(utc))
  minute = str(round((utc % 1) * 60))
  if len(hour) == 1:
    hour = "0" + hour
  if len(minute) == 1:
    minute = "0" + minute
  return(f'{hour}:{minute}')

def zone (time): # zone definition
  hour = math.floor(time)
  minute = str(round(time % 1))
  hourback = str(abs(hour))
  if len(str(hourback)) == 0:
    hourback = "0" + str(hourback)
  if hour < 0:
    hourback = "-" + hourback
  else:
    hourback = "+" + hourback
  if len(minute) == 1:
    minute = "0" + minute
  return(f'{hourback}:{minute}')
 
times = []
count = 0
gc = geonamescache.GeonamesCache()

print("     *---[КАЛЬКУЛЯТОР НОВЫХ ГОДОВ]---*     ")
while True:
    print()
    cities = []
    timevar = []
    if len(times) == 2 or times == []:
        times = []
        count += 1
        print(f'Рассчёт No. {count}')
        print()
        a = input("В каком грорде ты живёшь?  ")
    else:
        a = input("В каком городе живёт твой друг? -  ")
    matches = gc.search_cities(a, case_sensitive=False)
    for city in matches:
        def detect (): #detect definition
            if city['timezone'] != "Pacific/Kiritimati" or city['timezone'] != "Etc/GMT-14":
                booa = False
                booc = False
                for i in range(37):
                    booa = CityNames.index (city['timezone']) >= ZoneChange[i]
                    booc = CityNames.index (city['timezone']) <= ZoneChange[i+1]
                    if booa == booc:
                        return(Zones[i])
            else:
                return(14)
        cities.append (f'{str(len(cities)+1)}.) {city['name']} ({city['countrycode']}) UTC {zone (detect())}')
        timevar.append (detect())
    if len(cities) > 0:
        print()
        if len(cities) > 1:
            for i in range(len(cities)):
                print(cities[i])
            print()
            try:
                urbs = ((int(input("Выбери номер твоего города (Он на Английском) -  ")) - 1) % len(cities))
                print()
                print(f'Выбранно: {cities[urbs]}.')
            except:
                print()
                urbs = "A"
                print("Слушай: Номер города в Городах сверху!")
            if urbs != "A":
                times.append(timevar[urbs])
        else:
            print(f'Выбранно: {city['name']} ({city['countrycode']}) UTC {zone (detect())}')
            times.append(detect())
    else:
        print("ОШИБКА: НЕ НАЙДЕННЫЙ ГОРОД ИЛИ КАКАЯ-ТО ОШИБКА, ПОПРОБУЙ ЕЩЁ РАЗ.")
    if len(times) == 2:
        print()
        ans = (times[0] - times[1]) % 24
        print(f'Ответ: У друга в {convert(ans)} новый год.')
        print()
        variable = input("Нажми [ENTER]")
        print()
        print("     *-------------------------------*     ")
