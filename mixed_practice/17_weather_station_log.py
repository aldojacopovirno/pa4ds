# Assignment
# A text file contains the daily average temperatures recorded by some weather
# stations. Each line has the name of a station (a single word) and a temperature
# in degrees Celsius, separated by a space. Ask the user for the file name, e.g.
# mixed_practice/weather_log.txt, and read the records. Display an error message
# if the file does not exist, and skip each invalid line (wrong number of fields
# or non-numeric temperature) with a message. Group the temperatures by station
# and display, for each station, the number of readings and the minimum, maximum,
# and average temperature. Then display the station with the largest temperature
# range (maximum minus minimum). Finally, ask the user for a threshold and
# display how many readings of each station are above it.
#
# Solution

def read_records(filename: str) -> list[tuple[str, float]]:
    """Return a (station, temperature) tuple for each valid line of the file."""
    records: list[tuple[str, float]] = []

    with open(filename, encoding='utf-8') as file:
        for line_number, line in enumerate(file, start=1):
            fields = line.split()

            if len(fields) != 2:
                print(f"Line {line_number} skipped: it must have two fields.")
                continue

            # Only the conversion can raise ValueError, so only that is in try.
            try:
                temperature = float(fields[1])
            except ValueError:
                print(f"Line {line_number} skipped: the temperature is not a number.")
                continue

            records.append((fields[0], temperature))

    return records


def group_by_station(records: list[tuple[str, float]]) -> dict[str, list[float]]:
    """Return a dictionary from each station to the list of its temperatures."""
    stations: dict[str, list[float]] = {}

    for station, temperature in records:
        # The first record of a station creates its empty list.
        stations.setdefault(station, []).append(temperature)

    return stations


def temperature_range(temperatures: list[float]) -> float:
    """Return the difference between the highest and lowest temperature."""
    return max(temperatures) - min(temperatures)


def read_threshold() -> float:
    """Ask for a threshold temperature until the input is a number."""
    while True:
        try:
            return float(input("Threshold temperature (°C): "))
        except ValueError:
            print("That is not a number.")


def main() -> None:
    """Read a weather log and display the statistics of each station."""
    filename = input("File name: ")

    try:
        records = read_records(filename)
    except FileNotFoundError:
        print("Error: the file does not exist.")
        records = []

    stations = group_by_station(records)

    if len(stations) == 0:
        print("There are no valid records to analyze.")
    else:
        # Every station has at least one reading, so min, max, and the average
        # are always defined.
        for station, temperatures in stations.items():
            mean = sum(temperatures) / len(temperatures)
            print(f"{station}: {len(temperatures)} readings, "
                  f"min {min(temperatures):.1f} °C, max {max(temperatures):.1f} °C, "
                  f"average {mean:.1f} °C")

        # The key function makes max compare the ranges instead of the names.
        widest = max(stations, key=lambda station: temperature_range(stations[station]))
        print(f"Largest range: {widest} ({temperature_range(stations[widest]):.1f} °C)")

        threshold = read_threshold()
        print(f"Readings above {threshold:.1f} °C:")
        for station, temperatures in stations.items():
            count = 0
            for temperature in temperatures:
                if temperature > threshold:
                    count += 1
            print(f"{station}: {count}")


if __name__ == "__main__":
    main()
