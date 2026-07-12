import cv2
import sqlite3
import pickle
import os

from face_engine import load_face_model


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


DB_PATH = os.path.join(
    BASE_DIR,
    "../database/database.db"
)


app = load_face_model()



def create_database():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        name TEXT PRIMARY KEY,
        embedding BLOB
    )
    """)

    conn.commit()

    conn.close()



def register_student(name):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    camera = cv2.VideoCapture(0)


    print("Press S to save face")


    while True:

        ret, frame = camera.read()

        faces = app.get(frame)


        if len(faces)>0:


            face = faces[0]

            embedding = face.embedding


            cv2.imshow(
                "Register",
                frame
            )


            key = cv2.waitKey(1)


            if key == ord("s"):


                cursor.execute(
                    """
                    INSERT OR REPLACE INTO students
                    VALUES (?,?)
                    """,
                    (
                        name,
                        pickle.dumps(embedding)
                    )
                )


                conn.commit()


                print("Student Registered")

                break


        cv2.imshow(
            "Register",
            frame
        )


        if cv2.waitKey(1)==ord("q"):
            break



    camera.release()

    cv2.destroyAllWindows()

    conn.close()



if __name__=="__main__":

    create_database()

    name=input("Student name: ")

    register_student(name)