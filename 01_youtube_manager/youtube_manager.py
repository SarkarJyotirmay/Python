import json
import os

file_name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "youtube.txt")

def load_data():
    try:
        with open(file_name, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_data_helper(videos):
    try:
        with open(file_name, 'w') as file:
            json.dump(videos, file)
    except Exception as e:
        print(f"Error in saving data -> {e}")
    
        
        

def get_list_all_videos(videos):
    # videos coming from load_data that gives a json string 
    print("\n")
    print("*" * 70)
    for index,video in enumerate(videos, start=1):
        print(f"{index}. name-> {video['name']}, duration-> {video['duration']}")
    
def add_video(videos):
    vid_name = input("Enter video name: ")
    vid_time = input("Enter video duration: ")
    videos.append({"name":vid_name, "duration":vid_time})
   
    save_data_helper(videos)

def update_video(videos):
    update_number = int(input("Entre video number you want to update: "))
    new_vid_name = input("Enter new video name: ")
    new_vid_time = input("Enter new video duration: ")
    
    if 1 <= update_number <= len(videos):
        updated_video = {"name":new_vid_name, "duration":new_vid_time}
        videos.pop(update_number-1)
        videos.insert(update_number-1, updated_video)
        save_data_helper(videos)
    else:
        print("Entre a valid index to update")
        return

def delete_video(videos):
    delete_index = int(input("Entre the video number you want to delete "))
    if 1 <= delete_index <= len(videos):
        videos.pop(delete_index-1)
        save_data_helper(videos)
    else:
        print("Enter a valid index")
        return
       



def main():
    # store
    videos = load_data()
    
    while True:
        print("\nYour youtube manager | Enter your choise")
        print("1 for get list of all")
        print("2 to add a video")
        print("3 to update a video")
        print("4 to delete a video")
        print("5 to exit loop")
        
        choise = input("Enter your choise here ")
        
        # print(videos)

        match choise:
            case '1':
                get_list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:
                print("Invalid input! entrer a number between 1 and 5")

if __name__ == "__main__":
    main()
        
        