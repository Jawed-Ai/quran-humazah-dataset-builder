# exract_humaza.py
import os
import shutil

# ====== عدّل المسارات هنا ======
SOURCE_ROOT = r"./IqlabDataCollection"   # مسار الداتا الأصلية
TARGET_ROOT = r"./humaza"     # مسار الداتا الجديدة
# =================================

# أسماء الآيات بالترتيب
AYAH_NAMES = [
    "وَيْلٌ لِّكُلِّ هُمَزَةٍ لُّمَزَةٍ",
    "ٱلَّذِى جَمَعَ مَالًا وَعَدَّدَهُۥ",
    "يَحْسَبُ أَنَّ مَالَهُۥٓ أَخْلَدَهُۥ",
    "كَلَّا لَيُنۢبَذَنَّ فِى ٱلْحُطَمَةِ",
    "وَمَآ أَدْرَىٰكَ مَا ٱلْحُطَمَةُ",
    "نَارُ ٱللَّهِ ٱلْمُوقَدَةُ",
    "ٱلَّتِى تَطَّلِعُ عَلَى ٱلْأَفْـِٔدَةِ",
    "إِنَّهَا عَلَيْهِم مُّؤْصَدَةٌ",
    "فِى عَمَدٍ مُّمَدَّدَةٍ"
]

# الأكواد الجديدة للآيات
AYAH_CODES = [
    "104001",
    "104002",
    "104003",
    "104004",
    "104005",
    "104006",
    "104007",
    "104008",
    "104009"
]

def create_humazah_dataset():
    # مرّ على كل مجلد مستخدم
    for user_folder in os.listdir(SOURCE_ROOT):
        user_path = os.path.join(SOURCE_ROOT, user_folder)

        if not os.path.isdir(user_path):
            continue

        surah_path = os.path.join(user_path, "سورة الهمزة")

        # إذا ما عنده سورة الهمزة → تجاهل
        if not os.path.exists(surah_path):
            continue

        print(f"Processing: {user_folder}")

        # أنشئ مجلد المستخدم في الداتا الجديدة
        target_user_path = os.path.join(TARGET_ROOT, user_folder)
        os.makedirs(target_user_path, exist_ok=True)

        # مرّ على كل آية
        for ayah_name, ayah_code in zip(AYAH_NAMES, AYAH_CODES):
            ayah_path = os.path.join(surah_path, ayah_name)
            correct_path = os.path.join(ayah_path, "correct")

            if not os.path.exists(correct_path):
                continue

            audio_files = [
                f for f in os.listdir(correct_path)
                if f.endswith(".webm")
            ]

            for index, audio_file in enumerate(audio_files):
                source_file = os.path.join(correct_path, audio_file)

                # إعادة التسمية
                if index == 0:
                    new_name = f"{ayah_code}.webm"
                else:
                    new_name = f"{ayah_code}_{index+1}.webm"

                target_file = os.path.join(target_user_path, new_name)

                shutil.copy2(source_file, target_file)

    print("Done ✅ Dataset created successfully.")


if __name__ == "__main__":
    create_humazah_dataset()