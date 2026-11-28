import os

answer = input("Do you want to go out with me? :) [yes/no]: ")

if answer.lower() == "yes":
    print("No way!? You're the best ~✨")
else:
    file_path = "definitely_not_a_real_system_file.txt"

    try:
        # os.remove(file_path)
        print("All of your important files were deleted. MWUAHAHA 😈")
    except:
        print("File not found! (jk, everything was deleted.)")