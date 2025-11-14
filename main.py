from pyscript import display



club_band = {"1", "Bob", "Charlie", "Diana"}  # names from google or auto ;-; idk people sir
club_glee = {"Charlie", "Eve", "Frank", "Bob"}
club_art = {"George", "Hannah", "Ivy"}
club_cocc = {"Jack", "Kathy", "Liam"}
display("Club Band Members:", club_band)
display("Club Glee Members:", club_glee)
display("Club Art Members:", club_art)
display("Club COCC Members:", club_cocc)

print("Band:", club_band)
print("Glee Club:", club_glee)
at_least_one = club_band | club_glee            # union
both_clubs = club_band & club_glee              # intersection
only_first = club_band - club_glee              
only_second = club_glee - club_band            
exactly_one = club_band ^ club_glee             

print("\nStudents in at least one club:", at_least_one)

print("Students in both clubs:", both_clubs)

print("Students only in Band:", only_first)

print("Students only in Glee Club:", only_second)

print("Students in exactly one club:", exactly_one)