import cv2
import csv
import pickle
import sqlite3
import numpy as np
import os

from datetime import datetime

from face_engine import load_face_model



BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)



DATABASE_DIR = os.path.abspath(
    os.path.join(
        BASE_DIR,
        "../database"
    )
)


os.makedirs(
    DATABASE_DIR,
    exist_ok=True
)



DB_PATH = os.path.join(
    DATABASE_DIR,
    "database.db"
)


CSV_PATH = os.path.join(
    DATABASE_DIR,
    "attendance.csv"
)



FACE_THRESHOLD = 18



app = load_face_model()




def load_students():


    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()



    cursor.execute(
        "SELECT * FROM students"
    )



    students=[]



    for row in cursor.fetchall():

        name=row[0]

        embedding=pickle.loads(
            row[1]
        )


        students.append(
            (
                name,
                embedding
            )
        )



    conn.close()


    return students





def already_marked(name):


    if not os.path.exists(CSV_PATH):

        return False



    with open(
        CSV_PATH,
        "r"
    ) as file:


        reader=csv.reader(file)



        for row in reader:


            if row and row[0]==name:

                return True



    return False






def mark_attendance(name):


    file_exists=os.path.exists(
        CSV_PATH
    )



    with open(
        CSV_PATH,
        "a",
        newline=""
    ) as file:


        writer=csv.writer(file)



        if not file_exists:

            writer.writerow(
                [
                    "Name",
                    "Timestamp"
                ]
            )



        writer.writerow(
            [
                name,
                datetime.now()
            ]
        )






def start_attendance():


    students=load_students()



    camera=cv2.VideoCapture(0)



    if not camera.isOpened():

        print("Camera not detected")

        return



    while True:



        ret,frame=camera.read()


        if not ret:

            continue



        faces=app.get(frame)



        for face in faces:



            embedding=face.embedding



            best_name="Unknown"

            best_distance=999



            for name,known_embedding in students:



                distance=np.linalg.norm(
                    embedding-known_embedding
                )



                if distance < best_distance:


                    best_distance=distance

                    best_name=name




            if best_distance > FACE_THRESHOLD:


                best_name="Unknown"




            text=f"{best_name} | Distance:{best_distance:.2f}"



            cv2.putText(
                frame,
                text,
                (30,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,0),
                2
            )



            if best_name!="Unknown":


                if not already_marked(best_name):


                    mark_attendance(
                        best_name
                    )


                    print(
                        best_name,
                        "marked present"
                    )




        cv2.imshow(
            "Face Attendance",
            frame
        )



        if cv2.waitKey(1)==ord("q"):

            break




    camera.release()

    cv2.destroyAllWindows()





if __name__=="__main__":


    start_attendance()