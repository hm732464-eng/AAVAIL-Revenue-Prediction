import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

def train_model(df):
    # تدريب النموذج للتنبؤ بالإيرادات الرقمية
    X = df[['feature1', 'feature2']] # أمثلة للميزات
    y = df['revenue']
    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, 'model.visual_studio')
    return model
    
    
def predict(data):
    # تحميل الموديل
    model = joblib.load('model.visual_studio')
    
    # التأكد أن البيانات في شكل مصفوفة 2D (تحويل من Scalar لـ Array)
    import numpy as np
    # إذا كانت البيانات قادمة من الـ API كـ dictionary أو قيم مفردة
    query_data = np.array([1, 4]).reshape(1, -1) # استخدمي القيم الفعلية للميزات هنا
    
    return model.predict(query_data)
# أضيفي هذا الجزء في نهاية الملف تماماً
if __name__ == "__main__":
    import pandas as pd
    # إنشاء بيانات وهمية للتدريب لكي يعمل الكود ويحفظ الملف
    data = {'feature1': [1, 2, 3], 'feature2': [4, 5, 6], 'revenue': [10, 20, 30]}
    df_train = pd.DataFrame(data)
    
    # استدعاء الدالة لتدريب الموديل وحفظه
    print("Starting training...")
    train_model(df_train)