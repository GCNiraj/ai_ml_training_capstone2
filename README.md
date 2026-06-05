sparkml-fastapi-streamlit-diabetes/
│
├── app/
│   └── main.py
│
├── data/
│   └── diabetes.csv
│
├── model/
│   └── spark\_model/  
│
├── train.py  
├── prediction.py  
│
├── streamlit\_app.py  
│
├── requirements.txt
├── .gitignore
│
└── .github/
└── workflows/
	└── ci-cd.yml



pip install -r requirements.txt

python train.py

uvicorn app.app:app --reload --port 8000

http://127.0.0.1:8000



Test using curl:

$url="http://127.0.0.1:8000/predict"; $body=@{Pregnancies=2;Glucose=120;BloodPressure=70;SkinThickness=20;Insulin=85;BMI=28.5;DiabetesPedigreeFunction=0.5;Age=33}; $json=$body|ConvertTo-Json; Invoke-RestMethod -Uri $url -Method Post -Body $json -ContentType "application/json"

Step2:

http://127.0.0.1:8000/docs
Find POST /predict
Click "Try it out"

Enter JSON:

{
"Pregnancies": 2,
"Glucose": 120,
"BloodPressure": 70,
"SkinThickness": 20,
"Insulin": 85,
"BMI": 28.5,
"DiabetesPedigreeFunction": 0.5,
"Age": 33
}

