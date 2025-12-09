from buienradar.buienradar import (get_data, parse_data,
                                   CONTENT, RAINCONTENT, SUCCESS)

# minutes to look ahead for precipitation forecast
# (5..120)
timeframe = 45

# gps-coordinates for the weather data
latitude = 52.2
longitude = 4.43

result = get_data(latitude=latitude,
                  longitude=longitude,
                  )

if result.get(SUCCESS):
    data = result[CONTENT]
    raindata = result[RAINCONTENT]

    result = parse_data(data, raindata, latitude, longitude, timeframe)
    file = open("bestand", "w")
    result=str(result)
    file.write(result)
    file.close()
    x=result.find('exact_nl')
    print (x)
    z=x+45
    y=result[x:z]
    
    print (y)
    


