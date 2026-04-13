from users.models import User, PatientProfile, DoctorProfile

class UserRepository:
    @staticmethod
    def create_user(validated_data):
        # استخدام create_user مهم جداً لأنه يقوم بتشفير (Hashing) كلمة المرور تلقائياً
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role=validated_data.get('role', 'PATIENT'),
            phone_number=validated_data.get('phone_number', '')
        )
        return user
    
    @staticmethod
    def create_patient_profile(user):
        return PatientProfile.objects.get_or_create(user=user, defaults={'chronic_disease': ''})[0]

    @staticmethod
    def create_doctor_profile(user):
        return DoctorProfile.objects.get_or_create(user=user, defaults={'specialization': '', 'license_number': ''})[0]
    
    @staticmethod
    def update_patient_profile(user, data):
        # تحديث phone_number على المستخدم نفسه
        phone = data.pop('phone_number', None)
        if phone is not None:
            user.phone_number = phone
            user.save(update_fields=['phone_number'])

        profile = user.patient_profile
        for key, value in data.items():
            setattr(profile, key, value)
        profile.save()
        return profile

    @staticmethod
    def update_doctor_profile(user, data):
        # تحديث phone_number على المستخدم نفسه
        phone = data.pop('phone_number', None)
        if phone is not None:
            user.phone_number = phone
            user.save(update_fields=['phone_number'])

        profile = user.doctor_profile
        for key, value in data.items():
            setattr(profile, key, value)
        profile.save()
        return profile