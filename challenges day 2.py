stdid = input("Enter Student ID: ")
mail = input("Enter Email ID: ")
password = input("Enter Password: ")
referral = input("Enter Referral Code: ")
flag=0
if  (
    len(stdid) == 7 and
    stdid[0] == "C" and
    stdid[1] == "S" and
    stdid[2] == "E" and
    stdid[3] == "-" and
    stdid[4:7].isdigit() ):
    flag+=1
if (
    mail.count("@") >= 1 and
    mail.count(".") >= 1 and
    mail[0] != "@" and
    mail.endswith(".edu")
):
    flag += 1
if (len(password) >= 8 and password[0].isupper() and (
        "0" in password or "1" in password or "2" in password or
        "3" in password or "4" in password or "5" in password or
        "6" in password or "7" in password or "8" in password or
        "9" in password
    ) ):
    flag += 1
if (len(referral) == 6 and referral[0]=="R" and referral[1]=="E" and referral[2]=="F" and referral[3:5].isdigit() and referral[5] == "@"):
    flag += 1
if flag==4:
    print("APPROVED")
else:
    print("REJECTED")