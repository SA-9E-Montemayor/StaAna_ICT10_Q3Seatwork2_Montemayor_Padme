from pyscript import display, document

def check_intrams(e):

    document.getElementById("output").innerHTML = ""
    document.getElementById("image").innerHTML = ""

    # User input
    reg_status = document.querySelector('input[name="reg_status"]:checked').value
    med_status = document.querySelector('input[name="med_status"]:checked').value
    grade = int(document.getElementById("grade").value)
    section = document.getElementById("class_section").value

    # Eligibility checks
    if reg_status != "yes":
        display(
            "Not eligible: You are not registered for Intramurals. Please ask your PE teacher about the registration.",
            target="output"
        )
    elif med_status != "yes":
        display(
            "Not eligible: Medical clearance is required. Please visit the clinic.",
            target="output"
        )
    elif grade < 7 or grade > 10:
        display(
            "Not eligible: Only students in grades 7–10 can join Intramurals.",
            target="output"
        )
    else:
        # Chiikawa images for each team
        teams = {
            "emerald": {
                "msg": "Congratulations! You are part of Chiikawa!",
                "img": "https://i.pinimg.com/736x/10/cd/1f/10cd1f026177d9da409ae89290ebe2dd.jpg"
            },
            "ruby": {
                "msg": "Congratulations! You are part of Hachiware!",
                "img": "https://i.pinimg.com/736x/ea/e4/61/eae461ca744e2b3d53a046e3ea9aa1e2.jpg"
            },
            "sapphire": {
                "msg": "Congratulations! You are part of Usagi!",
                "img": "https://i.pinimg.com/736x/24/35/d7/2435d74e4a895a2570ea7c79c011912c.jpg"
            },
            "topaz": {
                "msg": "Congratulations! You are part of Momonga!",
                "img": "https://i.pinimg.com/736x/7b/4b/ee/7b4bee21c439ad685d9984442138d622.jpg"
            }
        }

        # Display the message
        display(teams[section]["msg"], target="output")

        # Display the team image
        document.getElementById("image").innerHTML = f'''
            <img src="{teams[section]["img"]}" 
                 alt="Team Image" 
                 width="150" 
                 style="border-radius:15px; box-shadow: 0 5px 15px rgba(0,0,0,0.2);">
        '''

