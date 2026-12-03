## Lucas Cantwell 12/2/26 agent card thing.


agentFirst = "Neru"
agentLast = "Mikamo"
agentNumber = "00"
clearanceText = " 4 "
missionCity = "Melennium Expo"
missionNote = "Infiltrate the " + missionCity + " and prevent the Psuodoscience club from interfering with the " + missionCity + " event."
unicode = "🧹"
title = "TOP SECRET AGENT DOSSIER"
border = "#" * (len(title) + 4)
codename = agentLast.upper() + "-" + agentNumber

print(border)
print("# " + title + " #")
print(border)
#name
print("Agent: " + agentFirst + " " + agentLast)
#codename
print("Codename: " + agentLast.upper() + "-" + agentNumber)
#email
print("Email: " + agentFirst.lower() + "." + agentLast.lower() + "@agency.gov")
#initials
print("Initials: " + agentFirst[0] + agentLast[0])
#last letter of last name
print("Last letter of last name: " + agentLast[-1])
#middle character of codename
print("Middle character of codename: " + agentLast[len(agentLast) // 2])
#clearance
print("Clearance: Level " + str(int(clearanceText)) + " " + "(Next level: " + str(int(clearanceText) + 1) + ")")
#initial codes
print("Initial Codes: " + str(ord("M")) + " " + str(ord("N")))
#encrypted initials
print("Encrypted Initials: " + str(chr(ord(agentFirst[0]) + 1)) + str(chr(ord(agentLast[0]) + 1)))
#redacted mission note
missionNoteRedacted = missionNote.replace(missionCity, "[REDACTED]")
print("Mission: " + missionNoteRedacted)
#momoi message
print("Handler says: \"If there's one thing that I know for sure, it's that I know nothing!\"")
#file
print("File: C:\\Agency\\Dossiers\\" + codename +".txt")
print("Status:     Active \nReview:     Complete")
#unicode
print(str(unicode) + " " + "Classified" + " " + str(unicode) + " " + "(symbol code: " + str(ord(unicode)) +")")
print(border)
