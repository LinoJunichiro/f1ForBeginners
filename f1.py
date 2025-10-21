# Define a function for team selection and driver information #
def team_selection():
    choices = ["Mercedes", "Red Bull", "Ferrari", "McLaren", "Alpine", "Aston Martin", "Haas", "Kick", "Williams", "Racing Bulls"] # List of F1 teams #
    print("Great! Here are the current F1 teams:")
    for t in choices: 
        print(t) # Print each team #

    # Ask the user which team they support #
    team_choice = input("Which team do you support? ").lower() # Convert input to lowercase for easier matching #
    team = {
        "mercedes": { # Mercedes team information #
            "message": "Great choice! Mercedes has been very successful in recent years.",
            "drivers": ["Kimi Antonelli", "George Russell"],
            "responses": {
                "Kimi Antonelli": "Kimi is great driver in the making this season.",
                "George Russell": "George has a lot of experience and it shows this s."
            }
        },
        "red bull": { # Red Bull team information #
            "message": "Red Bull is known for its aggressive racing style.",
            "drivers": ["Max Verstappen", "Yuki Tsunoda"],
            "responses": {
                "Max Verstappen": "Max is a phenomenal driver and a strong contender for the championship this season.",
                "Yuki Tsunoda": "Yuki is a solid driver and often surprises with his performance."
            }
        },
        "ferrari": { # Ferrari team information #
            "message": "Ferrari is one of the most iconic teams in F1 history.",
            "drivers": ["Charles Leclerc", "Lewis Hamilton"],
            "responses": {
                "Charles Leclerc": "Charles is a talented driver with a lot of potential.",
                "Lewis Hamilton": "Carlos is consistent and always brings his best to the track."
            }
        },
        "mclaren": { # McLaren team information #
            "message": "McLaren has a rich history in F1 and is making a strong comeback.",
            "drivers": ["Lando Norris", "Oscar Piastri"],
            "responses": {
                "Lando Norris": "Lando is a fan favorite and a championship contender this season.",
                "Oscar Piastri": "Oscar is a promising rookie with a bright future ahead this season."
            }
        },
        "alpine": { # Alpine team information #
            "message": "Alpine is known for its strong engineering and competitive cars.",
            "drivers": ["Franco Colapinto", "Pierre Gasly"],
            "responses": {
                "Franco Colapinto": "Franco is a solid rookie and often surprises with his performance.",
                "Pierre Gasly": "Pierre has shown great skill and determination on the track."
            }
        },
        "aston martin": { # Aston Martin team information #
            "message": "Aston Martin has been making waves in F1 recently.",
            "drivers": ["Fernando Alonso", "Lance Stroll"],
            "responses": {
                "Fernando Alonso": "Fernando is a seasoned veteran and always a threat on the track.",
                "Lance Stroll": "Lance has been improving steadily and shows great potential."
            }
        },
        "haas": { # Haas team information #
            "message": "Haas is a team that is steadily climbing the ranks in F1.",
            "drivers": ["Esteban Ocon", "Oliver Bearman"],
            "responses": {
                "Esteban Ocon": "Esteban is a good driver and sometimes delivers solid performances.",
                "Oliver Bearman": "Oliver is a solid rookie this season."
            }
        },
        "kick": { # Kick team information #
            "message": "Kick is a new team in F1 and is looking to make its mark.",
            "drivers": ["Gabriel Bortoleto", "Nico Hülkenberg"],
            "responses": {
                "Sergio Perez": "Gabriel Bortoleto is a solid rookie and often surprises with his performance this season.",
                "Nico Hülkenberg": "Nico is a great driver and brings a lot of experience to the team."
            }
        },
        "williams": { # Williams team information #
            "message": "Williams has a storied history in F1 and is working to return to its former glory.",
            "drivers": ["Carlos Sainz", "Alexander Albon"],
            "responses": {
                "Carlos": "Carlos is a great driver with a bright future ahead this season.",
                "Alexander Albon": "Alexander has shown great skill and determination on the track."
            }
        },
        "racing bulls": { # Racing Bulls team information #
            "message": "Racing Bulls is a team with a lot of potential and is looking to make a big impact in F1.",
            "drivers": ["Isaac Hadjar #6", "Liam Lawson #30"],
            "responses": {
                "Isaac Hadjar": "Isaac is a great rookie and always brings his best to the track.",
                "Liam Lawson": "Liam is a solid rookie with a great defense skill."
            }
        }
    }

    matched_team = None # Make sure matched team is None at the start #
    for teams in team.keys(): # Check if the team choice matches any team #
        if team_choice in teams: # If a match is found #
            matched_team = teams # Set matched team to the found team #
            break

    # respond based on matched team #
    if matched_team: # If a matched team is found #
        print(team[matched_team]["message"]) # Print team message #
        print("Here are the drivers for", matched_team + ":") # Show drivers in the matched team #
        for driver in team[matched_team]["drivers"]: # Loop through drivers #
            print(driver) # Print each driver #

        driver_choice = input("Which driver do you like the most? ").lower() # Ask user for their favorite driver #
        matched_driver = None # Make sure matched driver is None at the start #
        
        # put value to matched driver if found #
        for driver in team[matched_team]["drivers"]: # Loop through drivers #
            if driver_choice in driver.lower(): # If a match is found #
                matched_driver = driver # Set matched driver to the found driver #
                break
        
        # respond based on matched driver #
        if matched_driver: # If a matched driver is found #
            print(team[matched_team]["responses"][matched_driver]) # Print driver response #
        else:
            print(f"That driver is not in the team {matched_team}.") # If no matched driver is found #

print ("Welcome to the F1!")
f1 = input("Do you watch F1? ").lower() # Ask the user if they watch F1 #

if f1 in ["yes","y"]: # If the user watches F1 #
    beginner = input("Are you a beginner? ").lower() # Ask if the user is a beginner #
    if beginner in ["yes","y"]: # If the user is a beginner #
        print("Great! As a beginner, you might want to start with the 2025 season highlights and some documentaries about F1 history.")
        about = input("Would you like to know the basics of F1? ").lower() # Ask if the user wants to know the basics of F1 #
        if about in ["yes","y"]: # If the user wants to know the basics of F1 #

            # Provide basic information about F1 #
            basics = [
            "- Currently there are 10 teams in F1, each with 2 drivers.",
            "- The teams are: Mercedes, Red Bull, Ferrari, McLaren, Alpine, Aston Martin, Haas, Kick, Williams, Racing Bulls.",
            "- The F1 season consists of multiple races held around the world, known as Grands Prix.",
            "- Points are awarded based on finishing positions from 1-10th place, with additional points for the fastest lap.",
            "- The driver with the most points at the end of the season is crowned the World Champion.",
            "- The current F1 world champion is Max Verstappen from Red Bull.",
            "- The team with the most points is crowned the Constructor's Champion.",
            "-  current F1 constructor champion is McLaren.",
            "- For each race it consists of 3 practice sessions, a qualifying session, and a main race, where sometimes there's a sprint after the qualifying.",
            "- In free practice sessions, drivers test their cars and try different setups to optimize performance for the upcoming qualifying and race.",
            "- In the qualifying session, drivers compete to set the fastest lap time, which determines their starting position for the main races and sometimes for the sprint.",
            "- Before the main race starts, there's a formation lap where drivers warm up their tires and get into position on the grid.",
            "- In the main races, each driver must pit at least once before the race ends.",
            "- Pit stops are crucial for changing tires and making adjustments to the car, and they can significantly impact the ending of the race.",
            "- There are different types of tires used in F1, including soft, medium, and hard compounds, each with its own performance characteristics.",
            "- Weather conditions can greatly affect the cars performance and strategy during races and can lead to unexpected outcomes.",
            "- If a driver commits a rule violation, they may receive penalties such as time penalties, grid penalties, or even disqualification"
            "- If a driver crashes or has a mechanical failure, they may retire",
            "- There are different types of flags used in F1 to communicate with drivers, including yellow flags for caution, blue flags to indicate a faster car is approaching, and red flags to stop"
            "- Safety cars may be deployed if there are an incident on track that requires slowing down for the marshals to clear the track safely",
            "- At the end of the race, the top 3 finishers stand on the podium to receive their trophies and celebrate their achievements with champagne",
            "- The winner of the grandprix will receive 25 points, 2nd place gets 18 points, 3rd place gets 15 points, 4th place gets 12 points, 5th place gets 10 points, 6th place gets 8 points, 7th place gets 6 points, 8th place gets 4 points, 9th place gets 2 points, and 10th place gets 1 point",
            "- The fastest lap of the race will receive an additional point if they finish in the top 10",
            "- The national anthem of the grandprix winner's country is played during the podium ceremony",
            "- The national anthem of the constructor champion's country is played during the podium ceremony",
            "- For more detailed information, you can visit the official F1 website at https://www.formula1.com/"
            ]
            
            # Print 3 lines at a time and ask if the user wants to continue #
            i = 0 # Initialize index #
            while i < len(basics): # Loop through the basics list #
                for line in basics[i:i+3]: # Print 3 lines at a time #
                    print(line) # Print each line #
                i += 3 # Increment by 3 #

                if i < len(basics): # If there are more lines to print #
                    cont = input("Would you like to continue? (yes/no) ").lower() # Ask if the user wants to continue #
                    if cont not in ["yes","y"]: # If the user does not want to continue #
                        break
            pass
            print("\nNow let's move on to teams and drivers!")
            team_selection() # Call the team selection function #

        elif about in ["no","n"]: # If the user does not want to know the basics of F1 #
            print("No problem! Let's move on to teams and drivers.")
            team_selection() # Call the team selection function #

    elif beginner in ["no","n"]: # If the user is not a beginner #
        team_selection() # Call the team selection function #
 
elif f1 in ["no","n"]: # If the user does not watch F1 #
    print("No worries, F1 is not for everyone. You can always catch the highlights online!")
else:
    print("Yes or No only please.")