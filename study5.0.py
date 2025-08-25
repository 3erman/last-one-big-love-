names={
    "patient1":"ahmad",
    "patient2":"hamza",
    "patient3":"ezz  "
}
date={
    "patient1":"26/6/2025",
    "patient2":"25/7/2025",
    "patient3":"3/6/2025"
}
hour={
    "patient1":"10AM",
    "patient2":"1PM",
    "patient3":"3PM"
}
order=input("hello how can we help you today ?")
while True:
    if order == "exit" :
        print ("okay")
        break
    elif order == "add" :
        names["patient4"]=input("what is the patient name ?")
        date["patient4"]=input("what is the date for the appointment ?")
        hour["patient4"]=input("what time will the patient come ?")
        print (" all done ")
        break
    elif order=="delete" :
        remove =print("wich patient you want to remove ?")
        names=names.pop(remove)
        date=date.pop(remove)
        hour=hour.pop(remove)
        print (" all done ")
        break
    elif order=="print all":
        print (names["patient1"]," ",date["patient1"]," ",hour["patient1"])    
        print (names["patient2"]," ",date["patient2"]," ",hour["patient2"])
        print (names["patient3"]," ",date["patient3"]," ",hour["patient3"])
        break
    else :
        print ("sorry wrong input")
        break   