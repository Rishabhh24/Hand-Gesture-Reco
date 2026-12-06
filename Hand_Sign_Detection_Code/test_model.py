
import os
from keras.preprocessing import image
import numpy as np

import cv2
import pymysql as mdb

import time
from keras.models import load_model

classifier = load_model('Trained_model.h5')
classifier.evaluate()

#Prediction of single image
import numpy as np
from keras.preprocessing import image

def upd(disease, ids):
    
    mydb = mdb.connect(
      host="127.0.0.1",
      user="root",
      passwd="",
      database="food"
    )

    mycursor = mydb.cursor()

   

    sql = "UPDATE disease SET disease = %s WHERE id = %s"
    val = (disease, ids)

    mycursor.execute(sql, val)

    mydb.commit()
    mydb.close()
while True:
       mydb = mdb.connect(
          host="127.0.0.1",
          user="root",
          passwd="",
          database="370project"
        )

    mycursor = mydb.cursor()

    sql = "SELECT id,pic,disease FROM disease"


    mycursor.execute(sql)
    fine=0
    myresult = mycursor.fetchall()
    mydb.close()
    #print (myresult)
    for x in myresult:
      ids= str(x[0])
      pic=str(x[1])
      fl=str(x[2])
      #print (ids,pic,fl)
      if fl=='1':          
        image_path='imgsent/process/images/'+pic


       test_image = image.load_img(image_path, target_size=(64,64))
       test_image = image.img_to_array(test_image)
       test_image = np.expand_dims(test_image, axis = 0)
       result = classifier.predict(test_image)
       #training_set.class_indices
       print('Predicted Sign is:')
       print('')
       if result[0][0] == 1:
              result= 'A'
       elif result[0][1] == 1:
              result= 'B'
       elif result[0][2] == 1:
              result= 'C'
       elif result[0][3] == 1:
              result= 'D'
       elif result[0][4] == 1:
              result= 'E'
       elif result[0][5] == 1:
              result= 'F'
       elif result[0][6] == 1:
              result='G'
       elif result[0][7] == 1:
              result= 'H'
       elif result[0][8] == 1:
              result= 'I'
       elif result[0][9] == 1:
              result='J'
       elif result[0][10] == 1:
              result= 'K'
       elif result[0][11] == 1:
              result= 'L'
       elif result[0][12] == 1:
              result='M'
       elif result[0][13] == 1:
              result= 'N'
       elif result[0][14] == 1:
              result= 'O'
       elif result[0][15] == 1:
              result= 'P'
       elif result[0][16] == 1:
              result='Q'
       elif result[0][17] == 1:
              result= 'R'
       elif result[0][18] == 1:
              result= 'S'
       elif result[0][19] == 1:
              result= 'T'
       elif result[0][20] == 1:
              result= 'U'
       elif result[0][21] == 1:
              result= 'V'
       elif result[0][22] == 1:
              result= 'W'
       elif result[0][23] == 1:
              result= 'X'
       elif result[0][24] == 1:
              result= 'Y'
       elif result[0][25] == 1:
              result= 'Z'
       upd(result, ids)    

