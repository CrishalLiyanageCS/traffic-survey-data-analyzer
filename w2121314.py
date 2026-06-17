# Author: WELIWERIYA LIYANAGE CRISHAL SHANUKA PASAN LIYANAGE
# Date: 24.12.2024
# Student ID: w2121314

import tkinter as tk

# Task A: Input Validation
def validate_date_input():
    get_traffic_data_filename = "" # (dd - Day / mm - month / yyyy - year)
    while True:     # Start an infinite loop to continuously prompt the user for input
        restart = False  
        try:
            dd = int(input("Please enter the day of the survey in the format DD :"))  #Prompt the user to provide the validation date
            if not 1 <= dd <= 31:
                print(f"{dd} Out of range - values must be in the range 1 and 31")            
                continue
            else:
                if 1 <= dd <= 9:
                    dd = f"0{dd}"
                while True:     # Start an infinite loop to continuously prompt the user for input
                    try:
                        mm = input("Please enter the month of the survey in the format MM :")  # Prompt the user to provide the validation month
                        if not 1 <= int(mm) <= 12:
                            print(f"{mm} Out of range - values must be in the range 1 and 12")
                            continue
                        else:
                            if 1 <= int(mm) <= 9:
                                if not mm.startswith("0"): mm = f"0{mm}"
                            while True:     # Start an infinite loop to continuously prompt the user for input
                                try:
                                    yyyy = int(input("Please enter the year of the survey in the format YYYY :"))  # Prompt the user to provide the validation year
                                    if not 2000 <= yyyy <= 2024:
                                        print(f"{yyyy} Out of range - values must be in the range 2000 and 2024")
                                        continue
                                    elif mm == "02":
                                        if is_leap_year(yyyy):
                                            if int(dd) > 29:
                                                print("Invalid date. February in a leap year can have a maximum of 29 days.")
                                                restart = True
                                        elif int(dd) > 28:
                                            print("Invalid date. February in a non-leap year can have a maximum of 28 days.")
                                            restart = True
                                    elif mm in ["04", "06", "09", "11"]:  # April, June, September, November
                                        if int(dd) > 30:
                                            print("Invalid date. These months can have a maximum of 30 days.")
                                            restart = True
                                    break
                                except:
                                    print("Integer Required - Kindly input the numerical values .")
                            break
                    except:
                        print("Integer Required - Kindly input the numerical values .")
                if restart:
                    continue
                else:
                    get_traffic_data_filename = (f"traffic_data{dd}{mm}{yyyy}.csv")
                    return get_traffic_data_filename
        except:
            print("Integer Required - Kindly input the numerical values . ")

def is_leap_year(year):
    if year % 4 == 0:
        if year % 100 == 0:
            return year % 400 == 0
        else:
            return True
    else:
        return False    

def validate_continue_input():
    while True:             # Start an infinite loop to continuously prompt the user for input
        continue_user_input = input("Would you like to import another data set (Yes - Y / No - N) ? ")
        if continue_user_input == "Y":
            return True
        elif continue_user_input == "N":
            return False
        else:
            print("Invalid input. Please enter yes - 'Y' or No - 'N'.")


#Handle the data and implement a function to ensure reusability
# db_item ,means Traffic data base items

def process_total_vehicles(data):
    #Counts the total number of vehicles in the given data.
    vehicles_count = 0
    for db_item in data:
        if db_item[8]:
            vehicles_count += 1
    return vehicles_count

def process_total_trucks(data):
    #Counts the total number of trucks in the given data.
    trucks_count = 0
    for db_item in data:
        if db_item[8] :
            if "Truck" in db_item[8]:
                trucks_count += 1
    return trucks_count

def process_total_electric_vehicles(data):
    #Counts the total number of electric vehicles in the given data.
    electric_vehicle_count = 0
    for db_item in data:
        if db_item[9]:
            if "True" in db_item[9]:
                electric_vehicle_count += 1
    return electric_vehicle_count

def process_two_weeled_vehicles(data):
    #Counts the total number of two weeled vehicles in the given data.
    two_weeled_vehicles_count = 0
    for db_item in data:
        if db_item[8]:
            if "Motorcycle" in db_item:
                two_weeled_vehicles_count += 1
            elif "Scooter" in db_item:
                two_weeled_vehicles_count += 1
            elif "Bicycle" in db_item:
                two_weeled_vehicles_count += 1
    return two_weeled_vehicles_count

def process_filter_buses_by_junction_and_direction(data):
    #Counts the Buses By Junction and Direction in the given data.
    buses_by_junction_and_direction = 0
    for db_item in data:
        if db_item[0]:
            if "Elm Avenue/Rabbit Road" in db_item:
                if "N" in db_item[4]:
                    if "Buss" in db_item[8]:
                        buses_by_junction_and_direction += 1
    return buses_by_junction_and_direction

def process_filter_straight_vehicles_all_junctions(data):
    # Calculate the total number of vehicles that passed through both junctions without turning.
    straight_vehicles_all_junctions = 0
    for db_item in data:
        if db_item[3] == db_item[4]:
            if db_item[8]:
                straight_vehicles_all_junctions += 1
    return straight_vehicles_all_junctions

def process_truck_percentage(data):
    # Calculate the percentage of trucks among all recorded vehicles.
    trucks = process_total_trucks(data)
    vehicles = process_total_vehicles(data)
    truck_percentage = round((trucks / vehicles) * 100)
    return truck_percentage

def process_avg_bicycle_perhour(data):
    # Calculate the average number of bicycles per hour.
    bicycle_count = 0
    avg_bicycle_perhour = 0
    for db_item in data:
        if "Bicycle" in db_item[8]:
            bicycle_count += 1
    avg_bicycle_perhour = round(bicycle_count / 24)
    return avg_bicycle_perhour

def process_over_speeding_vehicles(data):
    # Count the number of vehicles exceeding the speed limit.
    over_speeding_vehicles_count = 0
    for db_item in data:
        if int(db_item[7]) > int(db_item[6]):
            if db_item[8]:
                over_speeding_vehicles_count += 1
    return over_speeding_vehicles_count

def process_total_vehicles_at_elmrabbit_junction(data):
    # Count the number of vehicles that passed through the Elm Avenue/Rabbit Road junction only.
    vehicles_at_elmrabbit_junction = 0
    for db_item in data:
        if "Elm Avenue/Rabbit Road" in db_item[0]:
            if db_item[8]:
                vehicles_at_elmrabbit_junction += 1
    return vehicles_at_elmrabbit_junction

def process_total_vehicles_at_hanwestway_junction(data):
    # Count the number of vehicles that passed through the Hanley Highway/Westway junction only.
    vehicles_at_hanwestway_junction = 0
    for db_item in data:
        if "Hanley Highway/Westway" in db_item[0]:
            if db_item[0]:
                vehicles_at_hanwestway_junction += 1
    return vehicles_at_hanwestway_junction

def process_peak_hour_vehicle_count_hanleywestway(data):
    # Find the hour with the highest traffic volume on Hanley Highway/Westway.
    busy_time_frame = []
    for db_item in data:
        if "Hanley Highway/Westway" in db_item[0]:
            busy_time_frame.append(db_item[2])

    hours = []

    for element in busy_time_frame:
        hours.append(element.split(":")[0])

    used = []
    rush_hour_total = []
    for hour in hours:
        if hour in used:
            continue
        used.append(hour)
        count = process_count(hour, hours)
        rush_hour_total.append((hour, count))
    #print(rush_hour_total)

    busiest_hour = 0
    highest_vehicle_count = 0

    for hour, count in rush_hour_total:
        if count > highest_vehicle_count:
            busiest_hour = hour
            highest_vehicle_count = count

    return (highest_vehicle_count, busiest_hour)

def process_scooter_percentage_elmrabbit(data):
    # Calculate the percentage of scooters among vehicles passing through Elm Avenue/Rabbit Road.
    scooter_percentage_elmrabbit = 0
    scooter_count_elmrabbit = 0
    total_vehicles_elmrabbit_junction = process_total_vehicles_at_elmrabbit_junction(data)
    for db_item in data:
        if "Elm Avenue/Rabbit Road" in db_item[0]:
            if "Scooter" in db_item[8]:
                scooter_count_elmrabbit += 1
        scooter_percentage_elmrabbit = int((scooter_count_elmrabbit) / total_vehicles_elmrabbit_junction * 100)
    return scooter_percentage_elmrabbit

def process_total_rain_hours(data):
    # Calculate the total duration of rainfall.
    rainy_hours = []        
    for db_item in data:
        if "Heavy Rain" in db_item[5]:
            rainy_hours.append(db_item[2])
        elif "Light Rain" in db_item[5]:
            rainy_hours.append(db_item[2])

    hours = []
    for element in rainy_hours:
        hours.append(element.split(":")[0])

    used = []
    rainy_hour_count = []
    for hour in hours:
        if hour in used:
            continue
        used.append(hour)
        count = process_count(hour, hours)
        rainy_hour_count.append(hour)
    rr = 0                   # rr stands for Rainy House       
    for count in rainy_hour_count:
        rr += 1
    return rr

def process_count(hour, hours):
    count = 0
    for hour_entry in hours:
        if hour == hour_entry:
            count = count + 1
    return count


# Task B: Processed Outcomes
def process_csv_data(file_path):
    try:

        traffic_data_file_name = file_path 
        f = open(file_path, "r")
        try:

            next(f)     #Skip the header row
            data = []
            for row in f:
                clean_row = row.split(",")  
                data.append(clean_row)

            compute_total_vehicles = (process_total_vehicles(data))
            compute_total_trucks = (process_total_trucks(data))
            compute_electric_vehicle_count = (process_total_electric_vehicles(data))
            compute_two_wheeled_vehicles = (process_two_weeled_vehicles(data))
            compute_buses_by_junctions_and_directions = (process_filter_buses_by_junction_and_direction(data))
            compute_straight_vehicles_across_all_junctions = (process_filter_straight_vehicles_all_junctions(data))
            compute_truck_percentage = (process_truck_percentage(data))
            compute_average_bicycles_per_hour = (process_avg_bicycle_perhour(data))
            compute_over_speeding_vehicles = (process_over_speeding_vehicles(data))
            compute_vehicles_at_elmrabbit_junction = (process_total_vehicles_at_elmrabbit_junction(data))
            compute_vehicles_at_hanwestway_junction = (process_total_vehicles_at_hanwestway_junction(data))
            compute_scooter_percentage_at_elmrabbit = (process_scooter_percentage_elmrabbit(data))
            compute_max_vehicle_count = (process_peak_hour_vehicle_count_hanleywestway(data)[0])
            compute_max_hour = (process_peak_hour_vehicle_count_hanleywestway(data)[1])
            compute_rainy_hours = (process_total_rain_hours(data))

            return {
                "compute_total_vehicles": compute_total_vehicles,
                "compute_total_trucks": compute_total_trucks,
                "compute_electric_vehicle_count": compute_electric_vehicle_count,
                "compute_two_wheeled_vehicles": compute_two_wheeled_vehicles,
                "compute_buses_by_junctions_and_directions": compute_buses_by_junctions_and_directions,
                "compute_straight_vehicles_across_all_junctions": compute_straight_vehicles_across_all_junctions,
                "compute_truck_percentage": compute_truck_percentage,
                "compute_average_bicycles_per_hour": compute_average_bicycles_per_hour,
                "compute_over_speeding_vehicles": compute_over_speeding_vehicles,
                "compute_vehicles_at_elmrabbit_junction": compute_vehicles_at_elmrabbit_junction,
                "compute_vehicles_at_hanwestway_junction": compute_vehicles_at_hanwestway_junction,
                "compute_scooter_percentage_at_elmrabbit": compute_scooter_percentage_at_elmrabbit,
                "compute_max_vehicle_count": compute_max_vehicle_count,
                "compute_max_hour": compute_max_hour,
                "compute_rainy_hours": compute_rainy_hours,
                "traffic_data_file_name": traffic_data_file_name,
                "data": data,
            }

        except IOError:
            raise Exception(f"Error occured while reading data from file {file_path}.")
        except Exception as e:
            raise Exception(f"An error occurred:  {e}")
        finally:
            f.close()
    except:
        raise Exception(f"No data file found for the date {file_path}.")


def display_outcomes(outcomes):
    """
    Displays the calculated outcomes in a clear and formatted way.
    """
    traffic_data_base = [
        f"data file selected is {outcomes["traffic_data_file_name"]}",
        f"The total number of vehicles recorded for this date is : {outcomes["compute_total_vehicles"]}",
        f"The total number of trucks recorded for this date is : {outcomes["compute_total_trucks"]}",
        f"The total number of electric vehicles for this date is : {outcomes["compute_electric_vehicle_count"]}",
        f"The total number of two-wheeled vehicles for this date is : {outcomes["compute_two_wheeled_vehicles"]}",
        f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is : {outcomes["compute_buses_by_junctions_and_directions"]}",
        f"The total number of Vehicles through both junctions not turning left or right is : {outcomes["compute_straight_vehicles_across_all_junctions"]}",
        f"The percentage of total vehicles recorded that are trucks for this date is: {outcomes["compute_truck_percentage"]}%",
        f"The average number of Bikes per hour for this date is : {outcomes["compute_average_bicycles_per_hour"]}",
        f"The total number of Vehicles recorded as over the speed limit for this date is :{outcomes["compute_over_speeding_vehicles"]}",
        f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is :{outcomes["compute_vehicles_at_elmrabbit_junction"]}",
        f"The total number of vehicles recorded through Hanley Highway/Westway junction is :{outcomes["compute_vehicles_at_hanwestway_junction"]}",
        f"{outcomes["compute_scooter_percentage_at_elmrabbit"]} % of vehicles recorded through Elm Avenue/Rabbit Road are scooters",
        f"The highest number of vehicles in an hour on Hanley Highway/Westway is :{outcomes["compute_max_vehicle_count"]}",
        f"The most vehicles through Hanley Highway/Westway were recorded between {outcomes["compute_max_hour"]}:00 and {int(outcomes["compute_max_hour"]) + 1}:00 ",
        f"The number of hours of rain for this date is : {outcomes["compute_rainy_hours"]}",
        
    ]
    #print(outcomes["data"])
    
    print("*"*20)
    print(traffic_data_base[0])
    print("*"*20)
    print(traffic_data_base[1])
    print(traffic_data_base[2])
    print(traffic_data_base[3])
    print(traffic_data_base[4])
    print(traffic_data_base[5])
    print(traffic_data_base[6])
    print(traffic_data_base[7])
    print(traffic_data_base[8])
    print(traffic_data_base[9])
    print(traffic_data_base[10])
    print(traffic_data_base[11])
    print(traffic_data_base[12])
    print(traffic_data_base[13])
    print(traffic_data_base[14])
    print(traffic_data_base[15])
    return traffic_data_base

# Task C: Save Results to Text File
def save_results_to_file(outcomes, file_name="results.txt"):
    try:
        # Open the file in read mode to check if it exists and has content
        try:
            with open(file_name, "r") as file:
                file_content = file.read().strip()
                file_exists = bool(file_content)  # Check if the file is not empty
        except FileNotFoundError:
            file_exists = False  # File does not exist

        # Open the file in append mode to add new content
        with open(file_name, "a") as file:
            if file_exists:
                file.write("\n******************************\n")  # Add a block separator if the file already has content

            for outcome in outcomes:
                file.write(f"{outcome}\n")  # Write each outcome to a new line

        print(f"Results saved to {file_name}.")
    except Exception as e:
        raise Exception(f"An error occurred while saving results:  {e}")


# Task D: Histogram Display

class HistogramApp:
    def __init__(self, traffic_data, date): 
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.traffic_data = traffic_data
        self.date = date
        self.root = tk.Tk()
        self.canvas = None  # Will hold the canvas for drawing
        

    def setup_window(self):
        """
        Sets up the Tkinter window and canvas for the histogram.
        """
        self.root.title(f"Histogram")
        self.canvas = tk.Canvas(self.root, width=1100, height=550)
        self.canvas.pack()

    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        
        
        self.canvas.create_line(50, 500, 1080, 500, arrow=tk.LAST)  # x-axis

        self.formated_date = self.date[12:20]
        self.rearrange_date = f"{self.formated_date[:2]}/{self.formated_date[2:4]}/{self.formated_date[4:]}"

        
        self.canvas.create_text(50, 10, text=f"Histogram of vehicle Frequency per Hour ( {self.rearrange_date} ) ", anchor="nw", font=("Times", 16))
        self.canvas.create_text(550, 535, text=f"Hours 00:00 to 24:00", anchor="center", font=("Arial", 10))

        margin = 50
        canvas_width = 1100
        canvas_height = 550
        bar_width = 15
        bar_spacing = 0 
        category_spacing = (canvas_width - 2 * margin) / len(self.traffic_data_history)
        max_height = canvas_height - 2 * margin
        

        # Determine the maximum value for scaling bars proportionally
        max_value = max(max(values) for values in self.traffic_data_history.values())
        #print(max_value)
        
        # Draw bars
        for i, (label, values) in enumerate(self.traffic_data_history.items()):
            # Compute the x-coordinates for the bars in each category
            x_start = margin + i * category_spacing
            bar1_x1 = x_start
            bar1_x2 = bar1_x1 + bar_width
            bar2_x1 = bar1_x2 + bar_spacing
            bar2_x2 = bar2_x1 + bar_width

            # Compute the heights for both bars
            bar1_height = (values[0] / max_value) * max_height
            bar2_height = (values[1] / max_value) * max_height
            y_base = canvas_height - margin

            # Draw the first bar
            self.canvas.create_rectangle(bar1_x1, y_base - bar1_height, bar1_x2, y_base, fill="light green")
            self.canvas.create_text(
                bar1_x1 + bar_width / 2, y_base - bar1_height - 10, text=str(values[0]), fill="black"
            )

            # Draw the second bar
            self.canvas.create_rectangle(bar2_x1, y_base - bar2_height, bar2_x2, y_base, fill="indian red")
            self.canvas.create_text(
                bar2_x1 + bar_width / 2, y_base - bar2_height - 10, text=str(values[1]), fill="black"
            )

            # Add label for the category
            self.canvas.create_text(
                (bar1_x1 + bar2_x2) / 2, y_base + 15, text=label, fill="black"
            )
        
        #Drawing logic goes here
        

    def add_legend(self):
        """
        Adds a legend to the histogram to indicate which bar corresponds to which junction.
        """
        
        self.canvas.create_rectangle(80, 50, 100, 70, fill="light green", outline="black")
        self.canvas.create_text(105, 55, text="Elm Avenue/Rabbit Road", anchor="nw" ,font=("Times", 11))

        self.canvas.create_rectangle(80, 75, 100, 95, fill="indian red", outline="black")
        self.canvas.create_text(105, 80, text="Hanley Highway/Westway", anchor="nw",font=("Times", 11))
        
    
        # Logic for adding a legend
    def count_vehicles_per_hour(self):
        junction_hour_count = {}  # Dictionary to hold counts per junction and hour

        for i, item in enumerate(self.traffic_data["data"]):

                # Extract relevant fields
                junction_name = item[0]  # Junction Name
                time_of_day = item[2]    # Time format: hh:mm:ss
                hour = time_of_day.split(':')[0]  # Extract hour (00-23)

                # Initialize hour if not already present
                if hour not in junction_hour_count:
                    junction_hour_count[hour] = {}

                # Initialize the junction count inside this hour
                if junction_name not in junction_hour_count[hour]:
                    junction_hour_count[hour][junction_name] = 0

                # Increment vehicle count
                junction_hour_count[hour][junction_name] += 1

        formatted_data = {}
        for hour, junctions in junction_hour_count.items():
            # Take counts for exactly two junctions
            counts = list(junctions.values())
            formatted_data[hour] = tuple(counts)

        return formatted_data

    
    def run(self):
        """
        Runs the Tkinter main loop to display the histogram.
        """
        self.traffic_data_history = self.count_vehicles_per_hour()
        self.setup_window()
        self.draw_histogram()
        self.add_legend()
        self.root.mainloop()

        # Tkinter main loop logic


# Task E: Code Loops to Handle Multiple CSV Files
class MultiCSVProcessor:
    def __init__(self):
        """
        Initializes the application for processing multiple CSV files.
        """
        self.current_data = None

    def load_csv_file(self, file_path):
        """
        Loads a CSV file and processes its data.
        """
        try:
            return process_csv_data(file_path)
        
        except Exception as e:
            print(f"Error loading file:{e}")

        # File loading and data extraction logic

    def clear_previous_data(self):
        """
        Clears data from the previous run to process a new dataset.
        """
        
        self.current_data = None
        print("Previous data has been cleared.")
        
        # Logic for clearing data

    def handle_user_interaction(self):
        """
        Handles user input for processing multiple files.
        """
        while True:
            file_path = validate_date_input()
            date = file_path

            self.current_data = self.load_csv_file(file_path)
            #print(self.current_data)

            if self.current_data:
                output_data = display_outcomes(self.current_data)
                save_results_to_file(output_data)

                #histogram
                histogram_app = HistogramApp(self.current_data,date)
                histogram_app.run()
                
            if self.current_data != None:
                self.clear_previous_data()

            if self.process_files() == False:
                print("Exiting the program.")
                break
              
            
        # Logic for user interaction

    def process_files(self):
        """
        Main loop for handling multiple CSV files until the user decides to quit.
        """
        if not validate_continue_input():
            return False
        # Loop logic for handling multiple files


if __name__ == "__main__":
    processor = MultiCSVProcessor()
    processor.handle_user_interaction()

 # if you have been contracted to do this assignment please do not remove this line


