import firebase_admin
from firebase_admin import credentials, firestore
from geopy.distance import geodesic


json_file = "ecoreward-fd5c6-firebase-adminsdk-fbsvc-1ee8c2ad7f.json"
if not firebase_admin._apps:
    cred = credentials.Certificate(json_file)
    firebase_admin.initialize_app(cred)

db = firestore.client()

def final_verification():
    try:
        
        tasks = db.collection("Task_Submissions").limit(1).stream()
        
        for task in tasks:
            data = task.to_dict()
            location = data.get("Location_Data", {})
            
            
            student_lat = location.get("Latitude")
            student_lon = location.get("Longitude")
            
            
            
            container_lat = 32.4801 
            container_lon = 44.4301

            if student_lat and student_lon:
                distance = geodesic((student_lat, student_lon), (container_lat, container_lon)).meters
                print(f"📊 الطالب موجود في إحداثيات: {student_lat}, {student_lon}")
                print(f"📏 المسافة عن الحاوية: {distance:.2f} متر")

                if distance <= 50:
                    print("✅ النتيجة: التطابق ممتاز! الطالب في الموقع الصحيح.")
                else:
                    print("❌ النتيجة: الطالب بعيد عن الحاوية.")
            else:
                print("⚠️ لم يتم العثور على إحداثيات بداخل Location_Data")

    except Exception as e:
        print(f"❌ خطأ في التنفيذ: {e}")

final_verification()