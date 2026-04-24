from pyscript import document

class Classmate:
    def __init__(self, name, section, favorite_subject): 
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hello! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."
classmates = [
    Classmate("Heleina", "Sapphire", "ICT"),
    Classmate("Carriena", "Sapphire", "English"),
    Classmate("Nia", "Ruby", "Science"),
    Classmate("Cas", "Topaz", "Filipino"),
    Classmate("Caleb", "Emerald", "Math")
]


# To add your classmate and to view their name in the list, you must click "view list" again
def add_classmate(e): #used to get the new classmate's name, section, and favorite subject
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    if name.strip() == "":
        return

    new_classmate = Classmate(name, section, subject)
    classmates.append(new_classmate)

    # clears inputs
    document.getElementById("name").value = ""
    document.getElementById("section").value = ""
    document.getElementById("subject").value = ""


# shows the list of classmates
def show_list(e):
    output = document.getElementById("output")
    output.innerHTML = ""

    for c in classmates:
        output.innerHTML += c.introduce() + "<br>"
