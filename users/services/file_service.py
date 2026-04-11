import cloudinary.uploader

class FileService:
    @staticmethod
    def upload_image(file_obj, folder_name="biocode_profiles"):
        """
        تستقبل هذه الدالة ملف الصورة وتقوم برفعه إلى Cloudinary
        وتعيد الرابط الآمن (Secure URL)
        """
        try:
            
            upload_result = cloudinary.uploader.upload(
                file_obj,
                folder=folder_name
            )
           
            return upload_result.get("secure_url")
            
        except Exception as e:
            raise Exception(f"فشل رفع الملف السحابي: {str(e)}")