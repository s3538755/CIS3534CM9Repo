#!/usr/bin/env python3
# networkFileRW.py
# Amyra Mohamed
# Date: November 12, 2025
# Summary of GPA 8 updates:
# - Added try/except clause to import the JSON module
# - Updated comments and file header
# - Ensured data is written to updated.txt and errors.txt

# ---->>>> Use a try/except clause to import the JSON module
try:
    import json
except ImportError:
    print("Count not find json module")

# ---->>>> Create file constants for the file names; file constants can be reused
# There are 2 files to read in this program: equip_r.txt and equip_s.txt
# There are 2 files to write in this program: updated.txt and errors.txt

UPDATE = "\nWhich device would you like to update "
QUIT = "(enter x to quit) "
NEW_IP = "What is the new IP address (111.111.111.111) "
SORRY = "Sorry, that is not a valid IP address\n"

# Function to get valid device
def getValidDevice(routers, switches):
    validDevice = False
    while not validDevice:
        device = input(UPDATE + QUIT).lower()
        if device in routers.keys():
            return device
        elif device in switches.keys():
            return device
        elif device == 'x':
            return device
        else:
            print("That device is not in the network inventory.")

# Function to get valid IP address
def getValidIP(invalidIPCount, invalidIPAddresses):
    validIP = False
    while not validIP:
        ipAddress = input(NEW_IP)
        octets = ipAddress.split('.')
        if len(octets) != 4:
            invalidIPCount += 1
            invalidIPAddresses.append(ipAddress)
            print(SORRY)
            continue

        try:
            valid = True
            for byte in octets:
                byte = int(byte)
                if byte < 0 or byte > 255:
                    valid = False
                    break

            if valid:
                return ipAddress, invalidIPCount
            else:
                invalidIPCount += 1
                invalidIPAddresses.append(ipAddress)
                print(SORRY)

        except ValueError:
            invalidIPCount += 1
            invalidIPAddresses.append(ipAddress)
            print(SORRY)

# ---->>>> Main function
def main():
    # Dictionaries
    routers = {}
    switches = {}

    # ---->>>> read routers and switches into dictionaries
    with open("equip_r.txt", "r") as routerFile:
        for line in routerFile:
            name, ip = line.strip().split()
            routers[name] = ip

    with open("equip_s.txt", "r") as switchFile:
        for line in switchFile:
            name, ip = line.strip().split()
            switches[name] = ip

    # Updated dictionary
    updated = {}
    invalidIPAddresses = []
    devicesUpdatedCount = 0
    invalidIPCount = 0

    quitNow = False

    print("Network Equipment Inventory\n")
    print("\tEquipment name\tIP address")
    for router, ipa in routers.items():
        print(f"\t{router}\t{ipa}")
    for switch, ipa in switches.items():
        print(f"\t{switch}\t{ipa}")

    while not quitNow:
        device = getValidDevice(routers, switches)
        if device == 'x':
            quitNow = True
            break

        ipAddress, invalidIPCount = getValidIP(invalidIPCount, invalidIPAddresses)

        if 'r' in device:
            routers[device] = ipAddress
        else:
            switches[device] = ipAddress

        devicesUpdatedCount += 1
        updated[device] = ipAddress
        print(device, "was updated; the new IP address is", ipAddress)

    print("\nSummary:")
    print("Number of devices updated:", devicesUpdatedCount)
    print("Number of invalid addresses attempted:", invalidIPCount)

    # ---->>>> Write results to files
    with open("updated.txt", "w") as updatedFile:
        for device, ip in updated.items():
            updatedFile.write(f"{device} {ip}\n")

    with open("errors.txt", "w") as errorFile:
        for bad in invalidIPAddresses:
            errorFile.write(f"{bad}\n")

    print("Updated equipment written to file updated.txt")
    print("List of invalid addresses written to file errors.txt")

# Top-level scope check
if __name__ == "__main__":
    main()




