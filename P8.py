# property tax program calculator 2
def getinput(msg):
    xin = float(input(msg))
    return xin

def main():
    AssesmentLevel = .10
    HomeOwnerEx = 500.43
    SeniorCEX = 357.45
    PropertyValue = 259440
    LocalTaxRate = 7.149
    StateEqualizer = 2.8032
    AssessedValue= 25944
    EqualizeValue =72726
    PropertyTaxBefore = 5199.18
    TotalPropertyTax = PropertyTaxBefore - HomeOwnerEx - SeniorCEX
    print(' Property tax due: ',TotalPropertyTax)
main()
