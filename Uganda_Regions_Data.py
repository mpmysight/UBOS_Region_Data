import requests
import csv
import time

BASE = "https://statistics.ubos.org/nphc/api/"

def get_subregions():
    return requests.get(BASE + "get_subregions.php").json()

def get_districts(subregion_code):
    return requests.get(BASE + f"get_districts.php?subregion_code={subregion_code}").json()

def get_counties(district_code):
    return requests.get(BASE + f"get_counties.php?district_code={district_code}").json()

def get_subcounties(county_code):
    return requests.get(BASE + f"get_subcounties.php?county_code={county_code}").json()

def get_parishes(district_code, subcounty_code):
    url = BASE + f"get_parishes.php?district_code={district_code}&subcounty_code={subcounty_code}"
    return requests.get(url).json()

rows = []
subregions = get_subregions()

for sub in subregions:
    sub_name = sub["name"]
    sub_code = sub["code"]
    print(f"Subregion: {sub_name}")
    
    districts = get_districts(sub_code)
    for dist in districts:
        dist_name = dist["name"]
        dist_code = dist["code"]
        print(f"District: {dist_name}")
        
        counties = get_counties(dist_code)
        for cnty in counties:
            cnty_name = cnty["name"]
            cnty_code = cnty["code"]
            
            subcounties = get_subcounties(cnty_code)
            for sc in subcounties:
                sc_name = sc["name"]
                sc_code = sc["code"]
                
                parishes = get_parishes(dist_code, sc_code)
                for parish in parishes:
                    parish_name = parish["name"]
                    
                    rows.append([sub_name, dist_name, cnty_name, sc_name, parish_name])
        
        # optional: small delay to avoid hammering server
        time.sleep(0.2)

# Save to CSV
with open("UBOS_Geog_Data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Subregion", "District", "County", "Subcounty", "Parish"])
    writer.writerows(rows)

print("UBOS_Geography File Created Successfully")
