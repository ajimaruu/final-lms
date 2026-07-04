import time
from celery import shared_task

@shared_task
def send_enrollment_email(student_email, course_title):
    """Tugas 1: Mengirim email saat student berhasil mendaftar (enroll)"""
    print(f"Memulai pengiriman email ke {student_email}...")
    time.sleep(3) 
    print(f"Email sukses dikirim ke {student_email} untuk kelas {course_title}")
    return f"Email sent to {student_email}"

@shared_task
def generate_certificate(student_name, course_title):
    """Tugas 2: Membuat sertifikat dalam bentuk PDF ketika kelas selesai"""
    print(f"Mulai generate sertifikat untuk {student_name}...")
    time.sleep(5) 
    print(f"Sertifikat selesai dibuat untuk kelas {course_title}")
    return f"Certificate generated for {student_name}"

@shared_task
def update_course_statistics():
    """Tugas 3: Di-trigger otomatis oleh Celery Beat untuk memperbarui statistik"""
    print("Menghitung ulang total enrollment untuk setiap course...")
    return "Course statistics updated successfully"

@shared_task
def export_course_report():
    """Tugas 4: Membuat laporan kursus (CSV) secara asynchronous"""
    print("Memulai proses export data ke CSV...")
    time.sleep(4) 
    print("File laporan CSV siap diunduh.")
    return "CSV Report generated"