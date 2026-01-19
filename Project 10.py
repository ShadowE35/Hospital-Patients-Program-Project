# ---------------------------------------------
# Name: E35
# Date: 11/26/2023
# Project: Project 10(OG file)
# Status: WIP
# Class: COSC 1336
# ---------------------------------------------
# Description
#   Write a program that computes a patient’s bill for a hospital stay. The 
# different components of the program are
#
# • The PatientAccount class will keep track of the patient’s charges. It will 
# keep track of the number of days spent in the hospital.
# • The surgery method will have the charges for at least five types of 
# surgery. It will update the charges member variable.
#
# When the patient checks out, the total charges will be displayed.

#----------------------------------------------------------------------------------------------------------------------------------------
#Formatting functions
# This function will display the start of the project
def projectStart():
    print('Start of Project 10')
    print('Written by: Eric Benitez')
    print('Date: November 26, 2023 ')
    print('-' * 70 )
    print('\tHere your write project information')
    print('-' * 70 + '\n')

# This function will display the start of the project
def projectEnd():
    print('-' * 70)
    print('End of Project 10')

#----------------------------------------------------------------------------------------------------------------------------------------
#Functions to different types of inputs and data validation
# This function will return an integer input from the user
def getIntegerData(prompt):
    while (True):
        try:
            value = int(input(prompt))
            if(value >= 0):
                return value

            print('\t\tError Message. Positive numbers ONLY!')
            
        except ValueError:
            print('\t\tError Message.  Enter numbers ONLY!')

# This function will return a float input from the user
def getFloatData(prompt):
    while (True):
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print('\t\tError Message.  Enter numbers ONLY!')

# This function will return a string input from the user
def getStringData(prompt):
    value = input(prompt)
    return value

# This function will return a string input from the user
def getCharData(prompt):

    while (True):
        value = input(prompt)

        value = value.upper()
        if (value in ['Y', 'N']):
            return value

        print('\t\tERROR Message: Wrong selection')

#Function will validate selection from service menu
def getSelectionData(prompt):

    while (True):
        value = input(prompt)

        value = value.upper()
        if (value in ['L', 'S', 'P', 'X']):
            return value

        print('\t\tERROR Message: Wrong selection')

#----------------------------------------------------------------------------------------------------------------------------------------
# class is for patient info
class Patient:
    def __init__(self, name):
        self.name = name
        self.day = None
        self.pharmacy = []
        self.pcost = []
        self.surgery = []
        self.scost = []

    def sumSurgeryCost(self):
        return sum(self.surgeryCost)

    def sumPharmacyCost(self):
        return sum (self.pharmacyCost)

    def totalCost(self):
        return self.day * 1000 + self.surgeryCost + self.pharmacyCost
    
        
    # Setters
    def setPharmacy(self, value):
        self.pharmacy.append(value)

    def setPharmaCost(self, value):
        self.pcost.append(value)

    def setSurgery(self, value):
        self.surgery.append(value)

    def setSurgCost(self, value):
        self.scost.append(value)

    def setDay(self, value):
        self.day = value

    # Getters
    def getName(self):
        return self.name

    def getDay(self):
        return self.day
    
    def dayCost(self):
        self.day = self.day * 1000

    def getPharmacy(self):
        return self.pharmacy

    def getPharmaCost(self):
        return self.pcost

    def getSurgery(self):
        return self.surgery

    def getSurgCost(self):
        return self.scost

#----------------------------------------------------------------------------------------------------------------------------------------
# class is for items 
class Items:
    def __init__(self, ItemNum, product, cost):
        self.ItemNum = ItemNum
        self.product = product
        self.cost = cost

    def getItemNum(self):
        return self.ItemNum

    def getProduct(self):
        return self.product

    def getCost(self):
        return self.cost
    
#----------------------------------------------------------------------------------------------------------------------------------------
# main program
def main(): 
    # Calls function to display the start of project
    projectStart()

    # Surgery list
    fileName = 'surgery.txt'
    surgery = []
    loadFile(fileName, surgery)

    # Pharmacy list
    fileName = 'pharmacy.txt'
    pharmacy = []
    loadFile(fileName, pharmacy)
    
    # Welcome sign
    startPatient(fileName, surgery, pharmacy)

    # Calls function to display the start of project
    projectEnd()

#----------------------------------------------------------------------------------------------------------------------------------------
# function will run most of the program 
def startPatient(fileName, surgery, pharmacy):
    print('-' * 70)
    print('Welcome to AllyBaba Patient Management System')
    while(True):
        print('-' * 70)
        print('')
        #Prompt to enter patient information
        RuReady = getCharData('\tAre you ready to enter Patient Information? (Y/N) ')
        #If user answers with no then program ends
        if(RuReady == 'N'):
            break
        print('')
        print('-' * 70)
        print('Hospital Patient Check-out')
        print('-' * 70)
        print('')
        #Variable and prompt to enter the name of the patient
        patient = getStringData('Name of Patient: ')
        #Use Patient class to create object
        myPatient = Patient(patient)
        #Initialize variables
        totalbill = 0
        #Lists for surgeries and medicines
        surgeries = []
        medicines = []
        #Cost for surgeries and medicine
        scost = 0
        pcost = 0
        #Amount of times surgery and medicine were selected
        stimes = 0
        ptimes = 0
        #Days stayed in the hospital variable
        stayL = 0
        #$Amount for days stayed at the hospital
        stayA = 0
        print('-' * 70)
        print('\tPatient service entry')
        print('\t\tL ..... enter length of stay')
        print('\t\tS ..... enter surgery menu')
        print('\t\tP ..... enter pharmacy menu')
        print('\t\tX ..... exit program and view bill summary')
        print('-' * 70)
        print('')
        #Loop goes trhough Service menu based on user entry
        while(True):
            #Prompt for user selection
            selection = getSelectionData('\tEnter your selection: ')
            #Selection for days stayed in the hospital
            if(selection == 'L'):
                stayLenght = getIntegerData('\tEnter the length of stay: ')
                myPatient.setDay(stayLenght)
                myPatient.dayCost()
                print('')
                print('\tAdding', stayLenght, 'days (at $1,000/day to patient bill)')
                stayA += myPatient.getDay()
                print('\tTotal amount for Hospital Stay: $', format(stayA, ',.02f'), sep = '')
                print('')
                totalbill += stayLenght * 1000
                stayL += stayLenght
                CheckOut()
            #Selection for surgeries
            elif(selection == 'S'):
               print('-' * 70)
               print('Surgery Menu')
               print('-' * 70)
               diplayProduct(surgery)
               print('-' * 70)
               print('')
               surgeryNum = getIntegerData('\tEnter a surgery: ') -1
               print('')
               scost += int(surgery[surgeryNum].getCost())
               sdcost = int(surgery[surgeryNum].getCost())
               sList = surgery[surgeryNum].getProduct(), surgery[surgeryNum].getCost()
               totalbill += int(surgery[surgeryNum].getCost())
               surgeries.append(sList)
               stimes += 1
               print('\tAdding ', surgery[surgeryNum].getProduct(), surgery[surgeryNum].getCost(), ' to patient bill.')
               print('\tSurgery Bill: $', format(sdcost, ',.02f'), sep = '')
               print('')
               CheckOut()
            #Selection for pharmacy
            elif(selection == 'P'):
               print('-' * 70)
               print('Pharmacy Menu')
               print('-' * 70)
               diplayProduct(pharmacy)
               print('-' * 70)
               print('')
               pharmacyNum = getIntegerData('\tEnter a medicine: ') -1
               print('')
               pcost += int(pharmacy[pharmacyNum].getCost())
               pdcost = int(pharmacy[pharmacyNum].getCost())
               pList = pharmacy[pharmacyNum].getProduct(), pharmacy[pharmacyNum].getCost()
               totalbill += int(pharmacy[pharmacyNum].getCost())
               medicines.append(pList)
               ptimes += 1
               print('\tAdding ', pharmacy[pharmacyNum].getProduct(), pharmacy[pharmacyNum].getCost(), 'to patient bill.')
               print('\tPharmacy Bill: $', format(pdcost, ',.02f'), sep = '')
               print('')
               CheckOut()
            #If x is selected then service menu ends and the summary bill will be displayed
            else:
                break
           
        print('-' * 70)
        #Display Summary bill
        print('Summary: Patient Bill')
        print('-' * 70)
        #Display name of patient
        print('\tName: ', myPatient.getName())
        print('')
        #Display days stayed in the hospital
        print('\tNumber of days in Hospital: ')
        displayDstay(stayL, stayA)
        print('')
        #Display surgery bill
        print('\tSurgery Bill')
        getSurgeryBill(surgeries, scost, stimes)
        print('')
        #Display pharmacy bill
        print('\tMedicine Bill')
        getPharmacyBill(medicines, pcost, ptimes)
        print('\t', '-' * 60)
        #Display total bill
        print('\tTotal Bill: ', "{:>23}{:>1}".format('$', format(totalbill, ',.02f'), sep = ''))
        print('\t', '-' * 60)
        print('-' * 70)
        print('')
        #Prompt to continue with another patient
        NextPatient = getCharData('Do you like to process another Patient? (Y/N)')
        print('')
        #If answer no to following prompt, then program ends
        if(NextPatient == 'N'):
            break

#General functions for main program function above
#----------------------------------------------------------------------------------------------------------------------------------------
#function will display days stayed in hospital
def displayDstay(stayL, stayA):

    if(stayL == 0):
        print('\t\t', stayL, 'days ', "{:>19}{:>1}".format('$', 0))
    else:
        print('\t\t', stayL, 'days ', "{:>19}{:>1}".format('$', format(stayA, ',.02f'), sep = ''))

# function will get bill for surgeries
def getSurgeryBill(surgeries, scost, stimes):
    index = 0
    for ctr in range(stimes):
        surgkey = surgeries[index][0]
        costVal = surgeries[index][1]
        costint = int(costVal)
        print('\t\t', surgkey, ' $', format(costint, ',.02f'), sep = '')
        index += 1
    print('')
    print('\t\t', 'Total Surgery ', "{:>12}{:>1}".format('$', format(scost, ',.02f'), sep = ''))

# function will get bill for medicines        
def getPharmacyBill(medicines, pcost, ptimes):
    med = 0
    for alt in range(ptimes):
        pharkey = medicines[med][0]
        pharVal = medicines[med][1]
        costInt = int(pharVal)
        print('\t\t', pharkey, ' $', format(costInt, ',.02f'), sep = '')
        med += 1
    print('')
    print('\t\t', 'Total Medicine ', "{:>11}{:>1}".format('$', format(pcost, ',.02f'), sep = ''))

# function will display list for medicines and surgeries
def diplayProduct(List):
    lenght = len(List)

    for ctr in range(lenght):
        print('\t', List[ctr].getItemNum(), end = '')
        print('\t', List[ctr].getProduct(), end = '')
        print('\t', List[ctr].getCost())

# function will load the text files that contains list for pharmacy and surgeries
def loadFile(fileName, productList):
    try:
        
        fileRead = open(fileName, 'r')
        index = 1
        
        for line in fileRead:
            line = line.strip('\n')
            newLine = line.split(',')

            name = newLine[0].capitalize()
            value = newLine[1]
            List = Items(index, name, value)
            productList.append(List)
            index = index + 1

                   
        fileRead.close()

    except FileNotFoundError:
        print('\t\tFile Not Found')

# function will display the main menu
def CheckOut():
    print('-' * 70)
    print('Hospital Patient Check-out')
    print('-' * 70)
     
    print('\tPatient service entry')
    print('\t\tL ..... enter length of stay')
    print('\t\tS ..... enter surgery menu')
    print('\t\tP ..... enter pharmacy menu')
    print('\t\tX ..... exit program and view bill summary')
    print('-' * 70)
    print('')

#----------------------------------------------------------------------------------------------------------------------------------------
#Calling the function main()
main() 