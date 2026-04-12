-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Apr 11, 2026 at 11:56 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `biocode_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `appointments_appointment`
--

CREATE TABLE `appointments_appointment` (
  `id` bigint(20) NOT NULL,
  `date` datetime(6) NOT NULL,
  `reason` longtext NOT NULL,
  `status` varchar(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `doctor_id` bigint(20) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `appointments_appointment`
--

INSERT INTO `appointments_appointment` (`id`, `date`, `reason`, `status`, `created_at`, `doctor_id`, `patient_id`) VALUES
(1, '2026-04-20 10:30:00.000000', 'أعاني من ألم مستمر في الصدر', 'ACCEPTED', '2026-04-10 19:16:15.888574', 3, 2);

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add content type', 4, 'add_contenttype'),
(14, 'Can change content type', 4, 'change_contenttype'),
(15, 'Can delete content type', 4, 'delete_contenttype'),
(16, 'Can view content type', 4, 'view_contenttype'),
(17, 'Can add session', 5, 'add_session'),
(18, 'Can change session', 5, 'change_session'),
(19, 'Can delete session', 5, 'delete_session'),
(20, 'Can view session', 5, 'view_session'),
(21, 'Can add user', 6, 'add_user'),
(22, 'Can change user', 6, 'change_user'),
(23, 'Can delete user', 6, 'delete_user'),
(24, 'Can view user', 6, 'view_user'),
(25, 'Can add doctor profile', 7, 'add_doctorprofile'),
(26, 'Can change doctor profile', 7, 'change_doctorprofile'),
(27, 'Can delete doctor profile', 7, 'delete_doctorprofile'),
(28, 'Can view doctor profile', 7, 'view_doctorprofile'),
(29, 'Can add patient profile', 8, 'add_patientprofile'),
(30, 'Can change patient profile', 8, 'change_patientprofile'),
(31, 'Can delete patient profile', 8, 'delete_patientprofile'),
(32, 'Can view patient profile', 8, 'view_patientprofile'),
(33, 'Can add appointment', 9, 'add_appointment'),
(34, 'Can change appointment', 9, 'change_appointment'),
(35, 'Can delete appointment', 9, 'delete_appointment'),
(36, 'Can view appointment', 9, 'view_appointment'),
(37, 'Can add medication', 10, 'add_medication'),
(38, 'Can change medication', 10, 'change_medication'),
(39, 'Can delete medication', 10, 'delete_medication'),
(40, 'Can view medication', 10, 'view_medication'),
(41, 'Can add medical record', 11, 'add_medicalrecord'),
(42, 'Can change medical record', 11, 'change_medicalrecord'),
(43, 'Can delete medical record', 11, 'delete_medicalrecord'),
(44, 'Can view medical record', 11, 'view_medicalrecord'),
(45, 'Can add post', 12, 'add_post'),
(46, 'Can change post', 12, 'change_post'),
(47, 'Can delete post', 12, 'delete_post'),
(48, 'Can view post', 12, 'view_post'),
(49, 'Can add doctor review', 13, 'add_doctorreview'),
(50, 'Can change doctor review', 13, 'change_doctorreview'),
(51, 'Can delete doctor review', 13, 'delete_doctorreview'),
(52, 'Can view doctor review', 13, 'view_doctorreview'),
(53, 'Can add task result', 14, 'add_taskresult'),
(54, 'Can change task result', 14, 'change_taskresult'),
(55, 'Can delete task result', 14, 'delete_taskresult'),
(56, 'Can view task result', 14, 'view_taskresult'),
(57, 'Can add chord counter', 15, 'add_chordcounter'),
(58, 'Can change chord counter', 15, 'change_chordcounter'),
(59, 'Can delete chord counter', 15, 'delete_chordcounter'),
(60, 'Can view chord counter', 15, 'view_chordcounter'),
(61, 'Can add group result', 16, 'add_groupresult'),
(62, 'Can change group result', 16, 'change_groupresult'),
(63, 'Can delete group result', 16, 'delete_groupresult'),
(64, 'Can view group result', 16, 'view_groupresult'),
(65, 'Can add otp record', 17, 'add_otprecord'),
(66, 'Can change otp record', 17, 'change_otprecord'),
(67, 'Can delete otp record', 17, 'delete_otprecord'),
(68, 'Can view otp record', 17, 'view_otprecord');

-- --------------------------------------------------------

--
-- Table structure for table `community_doctorreview`
--

CREATE TABLE `community_doctorreview` (
  `id` bigint(20) NOT NULL,
  `rating` int(11) NOT NULL,
  `comment` longtext DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `doctor_id` bigint(20) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `community_doctorreview`
--

INSERT INTO `community_doctorreview` (`id`, `rating`, `comment`, `created_at`, `doctor_id`, `patient_id`) VALUES
(1, 5, 'طبيب ممتاز ومحترف جداً، شكراً للبرنامج الذي اقترحه لي.', '2026-04-11 13:22:55.135942', 3, 2);

-- --------------------------------------------------------

--
-- Table structure for table `community_post`
--

CREATE TABLE `community_post` (
  `id` bigint(20) NOT NULL,
  `content` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `author_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `community_post`
--

INSERT INTO `community_post` (`id`, `content`, `created_at`, `author_id`) VALUES
(1, 'تجربتي مع عيادة د. محمد كانت ممتازة. تطبيق BIO CODE ساعدني جداً في تذكر مواعيد دواء الكونكور والأسبرين. أنصح الجميع بهذه العيادة!', '2026-04-11 13:27:07.787450', 2);

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `django_admin_log`
--

INSERT INTO `django_admin_log` (`id`, `action_time`, `object_id`, `object_repr`, `action_flag`, `change_message`, `content_type_id`, `user_id`) VALUES
(1, '2026-04-10 21:29:24.434913', '1', 'ملف المريض: ahmad_patient', 2, '[{\"changed\": {\"fields\": [\"Chronic disease\", \"Latitude\", \"Longitude\"]}}]', 8, 1),
(2, '2026-04-10 21:41:07.487244', '1', 'ملف الطبيب: mohammad', 2, '[{\"changed\": {\"fields\": [\"Specialization\"]}}]', 7, 1),
(3, '2026-04-11 20:18:13.217794', '4', 'Hussein - PATIENT', 1, '[{\"added\": {}}]', 6, 1),
(4, '2026-04-11 20:18:52.649771', '4', 'Hussein - PATIENT', 2, '[{\"changed\": {\"fields\": [\"First name\", \"Last name\", \"Email\"]}}]', 6, 1);

-- --------------------------------------------------------

--
-- Table structure for table `django_celery_results_chordcounter`
--

CREATE TABLE `django_celery_results_chordcounter` (
  `id` int(11) NOT NULL,
  `group_id` varchar(255) NOT NULL,
  `sub_tasks` longtext NOT NULL,
  `count` int(10) UNSIGNED NOT NULL CHECK (`count` >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_celery_results_groupresult`
--

CREATE TABLE `django_celery_results_groupresult` (
  `id` int(11) NOT NULL,
  `group_id` varchar(255) NOT NULL,
  `date_created` datetime(6) NOT NULL,
  `date_done` datetime(6) NOT NULL,
  `content_type` varchar(128) NOT NULL,
  `content_encoding` varchar(64) NOT NULL,
  `result` longtext DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_celery_results_taskresult`
--

CREATE TABLE `django_celery_results_taskresult` (
  `id` int(11) NOT NULL,
  `task_id` varchar(255) NOT NULL,
  `status` varchar(50) NOT NULL,
  `content_type` varchar(128) NOT NULL,
  `content_encoding` varchar(64) NOT NULL,
  `result` longtext DEFAULT NULL,
  `date_done` datetime(6) NOT NULL,
  `traceback` longtext DEFAULT NULL,
  `meta` longtext DEFAULT NULL,
  `task_args` longtext DEFAULT NULL,
  `task_kwargs` longtext DEFAULT NULL,
  `task_name` varchar(255) DEFAULT NULL,
  `worker` varchar(100) DEFAULT NULL,
  `date_created` datetime(6) NOT NULL,
  `periodic_task_name` varchar(255) DEFAULT NULL,
  `date_started` datetime(6) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `django_celery_results_taskresult`
--

INSERT INTO `django_celery_results_taskresult` (`id`, `task_id`, `status`, `content_type`, `content_encoding`, `result`, `date_done`, `traceback`, `meta`, `task_args`, `task_kwargs`, `task_name`, `worker`, `date_created`, `periodic_task_name`, `date_started`) VALUES
(1, '6136eacf-1e1b-498c-bf48-9caf5bbf9347', 'SUCCESS', 'application/json', 'utf-8', '\"\\u0641\\u0634\\u0644 \\u0625\\u0631\\u0633\\u0627\\u0644 \\u0627\\u0644\\u0625\\u064a\\u0645\\u064a\\u0644: [WinError 10060] A connection attempt failed because the connected party did not properly respond after a period of time, or established connection failed because connected host has failed to respond\"', '2026-04-11 18:12:28.563810', NULL, '{\"children\": []}', NULL, NULL, NULL, NULL, '2026-04-11 18:12:28.563810', NULL, NULL),
(2, '08d7e2a6-5e44-4325-9809-3a3a643db33d', 'SUCCESS', 'application/json', 'utf-8', '\"\\u0641\\u0634\\u0644 \\u0625\\u0631\\u0633\\u0627\\u0644 \\u0627\\u0644\\u0625\\u064a\\u0645\\u064a\\u0644: [WinError 10060] A connection attempt failed because the connected party did not properly respond after a period of time, or established connection failed because connected host has failed to respond\"', '2026-04-11 19:26:48.565558', NULL, '{\"children\": []}', NULL, NULL, NULL, NULL, '2026-04-11 19:26:48.565558', NULL, NULL),
(3, '0500ac0d-eef6-46d8-9882-f17109f65b4c', 'SUCCESS', 'application/json', 'utf-8', '\"\\u0641\\u0634\\u0644 \\u0625\\u0631\\u0633\\u0627\\u0644 \\u0627\\u0644\\u0625\\u064a\\u0645\\u064a\\u0644: [WinError 10060] A connection attempt failed because the connected party did not properly respond after a period of time, or established connection failed because connected host has failed to respond\"', '2026-04-11 19:33:09.389271', NULL, '{\"children\": []}', NULL, NULL, NULL, NULL, '2026-04-11 19:33:09.389271', NULL, NULL),
(4, '4b907d48-f135-47b3-97be-e0d99897c353', 'SUCCESS', 'application/json', 'utf-8', '\"\\u0641\\u0634\\u0644 \\u0625\\u0631\\u0633\\u0627\\u0644 \\u0627\\u0644\\u0625\\u064a\\u0645\\u064a\\u0644: [WinError 10060] A connection attempt failed because the connected party did not properly respond after a period of time, or established connection failed because connected host has failed to respond\"', '2026-04-11 19:46:32.076474', NULL, '{\"children\": []}', NULL, NULL, NULL, NULL, '2026-04-11 19:46:32.076474', NULL, NULL),
(5, '680b88f0-cf69-4b30-8905-f74c673e31d5', 'SUCCESS', 'application/json', 'utf-8', '\"\\u0641\\u0634\\u0644 \\u0625\\u0631\\u0633\\u0627\\u0644 \\u0627\\u0644\\u0625\\u064a\\u0645\\u064a\\u0644: (535, b\'5.7.8 Username and Password not accepted. For more information, go to\\\\n5.7.8  https://support.google.com/mail/?p=BadCredentials ffacd0b85a97d-43d63de2e4csm19814113f8f.2 - gsmtp\')\"', '2026-04-11 19:51:06.391713', NULL, '{\"children\": []}', NULL, NULL, NULL, NULL, '2026-04-11 19:51:06.391713', NULL, NULL),
(6, '6f7e870e-29ed-474f-8aac-d8dd4b511d81', 'SUCCESS', 'application/json', 'utf-8', '\"\\u062a\\u0645 \\u0625\\u0631\\u0633\\u0627\\u0644 \\u0627\\u0644\\u062a\\u0630\\u0643\\u064a\\u0631 \\u0628\\u0646\\u062c\\u0627\\u062d \\u0625\\u0644\\u0649 hossynalobesat@gmail.com\"', '2026-04-11 19:55:09.925890', NULL, '{\"children\": []}', NULL, NULL, NULL, NULL, '2026-04-11 19:55:09.925890', NULL, NULL),
(7, 'a9d7314b-ed3c-49ee-b96f-fadf2e2dbec8', 'SUCCESS', 'application/json', 'utf-8', '\"\\u062a\\u0645 \\u0625\\u0631\\u0633\\u0627\\u0644 \\u0627\\u0644\\u062a\\u0630\\u0643\\u064a\\u0631 \\u0628\\u0646\\u062c\\u0627\\u062d \\u0625\\u0644\\u0649 hossynalobesat@gmail.com\"', '2026-04-11 19:58:04.715401', NULL, '{\"children\": []}', NULL, NULL, NULL, NULL, '2026-04-11 19:58:04.715401', NULL, NULL),
(8, 'c4d1e15d-a18e-4123-8b9d-b2b45a22937a', 'SUCCESS', 'application/json', 'utf-8', '\"\\u062a\\u0645 \\u0625\\u0631\\u0633\\u0627\\u0644 \\u0631\\u0645\\u0632 OTP \\u0625\\u0644\\u0649 hossynalobesat@gmail.com\"', '2026-04-11 20:19:59.066393', NULL, '{\"children\": []}', NULL, NULL, NULL, NULL, '2026-04-11 20:19:59.066393', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(9, 'appointments', 'appointment'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(13, 'community', 'doctorreview'),
(12, 'community', 'post'),
(4, 'contenttypes', 'contenttype'),
(15, 'django_celery_results', 'chordcounter'),
(16, 'django_celery_results', 'groupresult'),
(14, 'django_celery_results', 'taskresult'),
(11, 'medical_logs', 'medicalrecord'),
(10, 'medical_logs', 'medication'),
(5, 'sessions', 'session'),
(7, 'users', 'doctorprofile'),
(17, 'users', 'otprecord'),
(8, 'users', 'patientprofile'),
(6, 'users', 'user');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` int(11) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-04-10 13:46:17.773621'),
(2, 'contenttypes', '0002_remove_content_type_name', '2026-04-10 13:46:17.824172'),
(3, 'auth', '0001_initial', '2026-04-10 13:46:17.935640'),
(4, 'auth', '0002_alter_permission_name_max_length', '2026-04-10 13:46:17.974750'),
(5, 'auth', '0003_alter_user_email_max_length', '2026-04-10 13:46:17.978265'),
(6, 'auth', '0004_alter_user_username_opts', '2026-04-10 13:46:17.981408'),
(7, 'auth', '0005_alter_user_last_login_null', '2026-04-10 13:46:17.998912'),
(8, 'auth', '0006_require_contenttypes_0002', '2026-04-10 13:46:17.999934'),
(9, 'auth', '0007_alter_validators_add_error_messages', '2026-04-10 13:46:18.002957'),
(10, 'auth', '0008_alter_user_username_max_length', '2026-04-10 13:46:18.006163'),
(11, 'auth', '0009_alter_user_last_name_max_length', '2026-04-10 13:46:18.009200'),
(12, 'auth', '0010_alter_group_name_max_length', '2026-04-10 13:46:18.016192'),
(13, 'auth', '0011_update_proxy_permissions', '2026-04-10 13:46:18.019526'),
(14, 'auth', '0012_alter_user_first_name_max_length', '2026-04-10 13:46:18.023387'),
(15, 'users', '0001_initial', '2026-04-10 13:46:18.158593'),
(16, 'admin', '0001_initial', '2026-04-10 13:46:18.211005'),
(17, 'admin', '0002_logentry_remove_auto_add', '2026-04-10 13:46:18.216148'),
(18, 'admin', '0003_logentry_add_action_flag_choices', '2026-04-10 13:46:18.219474'),
(19, 'sessions', '0001_initial', '2026-04-10 13:46:18.237818'),
(20, 'users', '0002_alter_user_id_doctorprofile_patientprofile', '2026-04-10 13:56:09.735170'),
(21, 'users', '0003_alter_doctorprofile_id_alter_patientprofile_id_and_more', '2026-04-10 14:26:54.401509'),
(22, 'users', '0004_doctorprofile_certificate_and_more', '2026-04-10 15:41:07.491624'),
(23, 'appointments', '0001_initial', '2026-04-10 19:15:49.031535'),
(24, 'medical_logs', '0001_initial', '2026-04-11 12:44:52.327706'),
(25, 'community', '0001_initial', '2026-04-11 13:16:56.562277'),
(26, 'django_celery_results', '0001_initial', '2026-04-11 15:54:51.980860'),
(27, 'django_celery_results', '0002_add_task_name_args_kwargs', '2026-04-11 15:54:51.995950'),
(28, 'django_celery_results', '0003_auto_20181106_1101', '2026-04-11 15:54:52.000319'),
(29, 'django_celery_results', '0004_auto_20190516_0412', '2026-04-11 15:54:52.033348'),
(30, 'django_celery_results', '0005_taskresult_worker', '2026-04-11 15:54:52.043727'),
(31, 'django_celery_results', '0006_taskresult_date_created', '2026-04-11 15:54:52.067715'),
(32, 'django_celery_results', '0007_remove_taskresult_hidden', '2026-04-11 15:54:52.075404'),
(33, 'django_celery_results', '0008_chordcounter', '2026-04-11 15:54:52.091042'),
(34, 'django_celery_results', '0009_groupresult', '2026-04-11 15:54:53.473764'),
(35, 'django_celery_results', '0010_remove_duplicate_indices', '2026-04-11 15:54:53.479031'),
(36, 'django_celery_results', '0011_taskresult_periodic_task_name', '2026-04-11 15:54:53.484887'),
(37, 'django_celery_results', '0012_taskresult_date_started', '2026-04-11 15:54:53.491048'),
(38, 'django_celery_results', '0013_taskresult_django_cele_periodi_1993cf_idx', '2026-04-11 15:54:53.500951'),
(39, 'django_celery_results', '0014_alter_taskresult_status', '2026-04-11 15:54:53.502986'),
(40, 'users', '0005_otprecord', '2026-04-11 20:02:35.600180');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('1vv1lvpu7sehlvu22t2pidjjchsiz1j9', '.eJxVjDsOwjAQBe_iGln-bTampOcMlr3r4ACypTipEHeHSCmgfTPzXiLEbS1h63kJM4uz0OL0u6VIj1x3wPdYb01Sq-syJ7kr8qBdXhvn5-Vw_w5K7OVb53FInkkb5ikqYO_QTIiEltyANnoyOQEr1ApAoQWrMSdkBaMDJhDvD-igN3o:1wBCDa:CrNATxSP0Hjadid1WmQF8g3ZlIIn-Xn96UfZLHONci4', '2026-04-24 13:48:18.086729');

-- --------------------------------------------------------

--
-- Table structure for table `medical_logs_medicalrecord`
--

CREATE TABLE `medical_logs_medicalrecord` (
  `id` bigint(20) NOT NULL,
  `diagnosis` longtext NOT NULL,
  `symptoms_noted` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `appointment_id` bigint(20) DEFAULT NULL,
  `doctor_id` bigint(20) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `medical_logs_medicalrecord`
--

INSERT INTO `medical_logs_medicalrecord` (`id`, `diagnosis`, `symptoms_noted`, `created_at`, `appointment_id`, `doctor_id`, `patient_id`) VALUES
(1, 'ارتفاع في ضغط الدم مع بوادر ضعف في عضلة القلب', 'ألم في الصدر، ضيق تنفس عند المجهود', '2026-04-11 12:56:59.657451', NULL, 3, 2);

-- --------------------------------------------------------

--
-- Table structure for table `medical_logs_medication`
--

CREATE TABLE `medical_logs_medication` (
  `id` bigint(20) NOT NULL,
  `medication_name` varchar(255) NOT NULL,
  `dosage` varchar(100) NOT NULL,
  `frequency_per_day` int(11) NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `record_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `medical_logs_medication`
--

INSERT INTO `medical_logs_medication` (`id`, `medication_name`, `dosage`, `frequency_per_day`, `start_date`, `end_date`, `record_id`) VALUES
(1, 'Aspirin', '100mg', 1, '2026-04-12', '2026-05-12', 1),
(2, 'Concor', '5mg', 2, '2026-04-12', '2026-04-26', 1);

-- --------------------------------------------------------

--
-- Table structure for table `users_doctorprofile`
--

CREATE TABLE `users_doctorprofile` (
  `id` bigint(20) NOT NULL,
  `specialization` varchar(100) NOT NULL,
  `clinic_latitude` double DEFAULT NULL,
  `clinic_longitude` double DEFAULT NULL,
  `license_number` varchar(50) NOT NULL,
  `user_id` bigint(20) NOT NULL,
  `certificate` varchar(500) DEFAULT NULL,
  `profile_picture` varchar(500) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `users_doctorprofile`
--

INSERT INTO `users_doctorprofile` (`id`, `specialization`, `clinic_latitude`, `clinic_longitude`, `license_number`, `user_id`, `certificate`, `profile_picture`) VALUES
(1, 'Cardiology', 31.9539, 35.9106, 'MED-2026-9988', 3, NULL, 'https://res.cloudinary.com/dcc0fi1ul/image/upload/v1775840678/profiles/wu66qnf5wlf2hkc0hgvg.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `users_otprecord`
--

CREATE TABLE `users_otprecord` (
  `id` bigint(20) NOT NULL,
  `otp_code` varchar(6) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `is_used` tinyint(1) NOT NULL,
  `user_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `users_otprecord`
--

INSERT INTO `users_otprecord` (`id`, `otp_code`, `created_at`, `is_used`, `user_id`) VALUES
(1, '444955', '2026-04-11 20:19:57.296196', 0, 4);

-- --------------------------------------------------------

--
-- Table structure for table `users_patientprofile`
--

CREATE TABLE `users_patientprofile` (
  `id` bigint(20) NOT NULL,
  `chronic_disease` varchar(100) NOT NULL,
  `latitude` double DEFAULT NULL,
  `longitude` double DEFAULT NULL,
  `user_id` bigint(20) NOT NULL,
  `profile_picture` varchar(500) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `users_patientprofile`
--

INSERT INTO `users_patientprofile` (`id`, `chronic_disease`, `latitude`, `longitude`, `user_id`, `profile_picture`) VALUES
(1, 'cancer', 31.96, 35.92, 2, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `users_user`
--

CREATE TABLE `users_user` (
  `id` bigint(20) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  `role` varchar(10) NOT NULL,
  `email` varchar(254) NOT NULL,
  `phone_number` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `users_user`
--

INSERT INTO `users_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `is_staff`, `is_active`, `date_joined`, `role`, `email`, `phone_number`) VALUES
(1, 'pbkdf2_sha256$720000$H8aT0O0k01Binj0jyfh6uP$tweuUcRjBaaz1JrzXxxZVPBlAoXcx7p7ZAxaAknCJ14=', '2026-04-10 13:48:18.084521', 1, 'admin', '', '', 1, 1, '2026-04-10 13:47:38.173894', 'PATIENT', 'admin@biocode.com', NULL),
(2, 'pbkdf2_sha256$720000$H8nFJ7Jljkjdj3qvGXejB8$ZrK1bxOT05Fg3z2KvOVhTHjNviob5M2olR5dcaXQX3M=', NULL, 0, 'ahmad_patient', '', '', 0, 1, '2026-04-10 14:20:02.267788', 'PATIENT', 'ahmad@example.com', '0791234567'),
(3, 'pbkdf2_sha256$720000$y5TM92jxlugsB8rQJ1yCTd$rPAr7gyNDPBVFbJakV1msnmhexfTscCrxFc12IdCrGg=', NULL, 0, 'mohammad', '', '', 0, 1, '2026-04-10 14:21:08.937885', 'DOCTOR', 'mohammad@example.com', '0791234567'),
(4, 'pbkdf2_sha256$720000$Mg2qLksiyv0rl8CoGEqCNI$XmcXskhdJh+XWUVBKcN67zBcIUTGqS6vusyyXsPLJYE=', NULL, 0, 'Hussein', 'Hussein', 'ALEBESIAT', 0, 1, '2026-04-11 20:18:12.000000', 'PATIENT', 'hossynalobesat@gmail.com', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `users_user_groups`
--

CREATE TABLE `users_user_groups` (
  `id` int(11) NOT NULL,
  `user_id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `users_user_user_permissions`
--

CREATE TABLE `users_user_user_permissions` (
  `id` int(11) NOT NULL,
  `user_id` bigint(20) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `appointments_appointment`
--
ALTER TABLE `appointments_appointment`
  ADD PRIMARY KEY (`id`),
  ADD KEY `appointments_appointment_doctor_id_fb58c3a1_fk_users_user_id` (`doctor_id`),
  ADD KEY `appointments_appointment_patient_id_631d13da_fk_users_user_id` (`patient_id`);

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `community_doctorreview`
--
ALTER TABLE `community_doctorreview`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `community_doctorreview_patient_id_doctor_id_451a43b7_uniq` (`patient_id`,`doctor_id`),
  ADD KEY `community_doctorreview_doctor_id_8813d98c_fk_users_user_id` (`doctor_id`);

--
-- Indexes for table `community_post`
--
ALTER TABLE `community_post`
  ADD PRIMARY KEY (`id`),
  ADD KEY `community_post_author_id_a6c5f564_fk_users_user_id` (`author_id`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk` (`user_id`);

--
-- Indexes for table `django_celery_results_chordcounter`
--
ALTER TABLE `django_celery_results_chordcounter`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `group_id` (`group_id`);

--
-- Indexes for table `django_celery_results_groupresult`
--
ALTER TABLE `django_celery_results_groupresult`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `group_id` (`group_id`),
  ADD KEY `django_cele_date_cr_bd6c1d_idx` (`date_created`),
  ADD KEY `django_cele_date_do_caae0e_idx` (`date_done`);

--
-- Indexes for table `django_celery_results_taskresult`
--
ALTER TABLE `django_celery_results_taskresult`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `task_id` (`task_id`),
  ADD KEY `django_cele_task_na_08aec9_idx` (`task_name`),
  ADD KEY `django_cele_status_9b6201_idx` (`status`),
  ADD KEY `django_cele_worker_d54dd8_idx` (`worker`),
  ADD KEY `django_cele_date_cr_f04a50_idx` (`date_created`),
  ADD KEY `django_cele_date_do_f59aad_idx` (`date_done`),
  ADD KEY `django_cele_periodi_1993cf_idx` (`periodic_task_name`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indexes for table `medical_logs_medicalrecord`
--
ALTER TABLE `medical_logs_medicalrecord`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `appointment_id` (`appointment_id`),
  ADD KEY `medical_logs_medicalrecord_doctor_id_68f9e1de_fk_users_user_id` (`doctor_id`),
  ADD KEY `medical_logs_medicalrecord_patient_id_26e0772b_fk_users_user_id` (`patient_id`);

--
-- Indexes for table `medical_logs_medication`
--
ALTER TABLE `medical_logs_medication`
  ADD PRIMARY KEY (`id`),
  ADD KEY `medical_logs_medicat_record_id_360b908b_fk_medical_l` (`record_id`);

--
-- Indexes for table `users_doctorprofile`
--
ALTER TABLE `users_doctorprofile`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `users_otprecord`
--
ALTER TABLE `users_otprecord`
  ADD PRIMARY KEY (`id`),
  ADD KEY `users_otprecord_user_id_73b50db7_fk_users_user_id` (`user_id`);

--
-- Indexes for table `users_patientprofile`
--
ALTER TABLE `users_patientprofile`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `users_user`
--
ALTER TABLE `users_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indexes for table `users_user_groups`
--
ALTER TABLE `users_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `users_user_groups_user_id_group_id_b88eab82_uniq` (`user_id`,`group_id`),
  ADD KEY `users_user_groups_group_id_9afc8d0e_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `users_user_user_permissions`
--
ALTER TABLE `users_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `users_user_user_permissions_user_id_permission_id_43338c45_uniq` (`user_id`,`permission_id`),
  ADD KEY `users_user_user_perm_permission_id_0b93982e_fk_auth_perm` (`permission_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `appointments_appointment`
--
ALTER TABLE `appointments_appointment`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=69;

--
-- AUTO_INCREMENT for table `community_doctorreview`
--
ALTER TABLE `community_doctorreview`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `community_post`
--
ALTER TABLE `community_post`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `django_celery_results_chordcounter`
--
ALTER TABLE `django_celery_results_chordcounter`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_celery_results_groupresult`
--
ALTER TABLE `django_celery_results_groupresult`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_celery_results_taskresult`
--
ALTER TABLE `django_celery_results_taskresult`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=41;

--
-- AUTO_INCREMENT for table `medical_logs_medicalrecord`
--
ALTER TABLE `medical_logs_medicalrecord`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `medical_logs_medication`
--
ALTER TABLE `medical_logs_medication`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `users_doctorprofile`
--
ALTER TABLE `users_doctorprofile`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `users_otprecord`
--
ALTER TABLE `users_otprecord`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `users_patientprofile`
--
ALTER TABLE `users_patientprofile`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `users_user`
--
ALTER TABLE `users_user`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `users_user_groups`
--
ALTER TABLE `users_user_groups`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `users_user_user_permissions`
--
ALTER TABLE `users_user_user_permissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `appointments_appointment`
--
ALTER TABLE `appointments_appointment`
  ADD CONSTRAINT `appointments_appointment_doctor_id_fb58c3a1_fk_users_user_id` FOREIGN KEY (`doctor_id`) REFERENCES `users_user` (`id`),
  ADD CONSTRAINT `appointments_appointment_patient_id_631d13da_fk_users_user_id` FOREIGN KEY (`patient_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `community_doctorreview`
--
ALTER TABLE `community_doctorreview`
  ADD CONSTRAINT `community_doctorreview_doctor_id_8813d98c_fk_users_user_id` FOREIGN KEY (`doctor_id`) REFERENCES `users_user` (`id`),
  ADD CONSTRAINT `community_doctorreview_patient_id_f1c0d0ed_fk_users_user_id` FOREIGN KEY (`patient_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `community_post`
--
ALTER TABLE `community_post`
  ADD CONSTRAINT `community_post_author_id_a6c5f564_fk_users_user_id` FOREIGN KEY (`author_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `medical_logs_medicalrecord`
--
ALTER TABLE `medical_logs_medicalrecord`
  ADD CONSTRAINT `medical_logs_medical_appointment_id_df46b472_fk_appointme` FOREIGN KEY (`appointment_id`) REFERENCES `appointments_appointment` (`id`),
  ADD CONSTRAINT `medical_logs_medicalrecord_doctor_id_68f9e1de_fk_users_user_id` FOREIGN KEY (`doctor_id`) REFERENCES `users_user` (`id`),
  ADD CONSTRAINT `medical_logs_medicalrecord_patient_id_26e0772b_fk_users_user_id` FOREIGN KEY (`patient_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `medical_logs_medication`
--
ALTER TABLE `medical_logs_medication`
  ADD CONSTRAINT `medical_logs_medicat_record_id_360b908b_fk_medical_l` FOREIGN KEY (`record_id`) REFERENCES `medical_logs_medicalrecord` (`id`);

--
-- Constraints for table `users_doctorprofile`
--
ALTER TABLE `users_doctorprofile`
  ADD CONSTRAINT `users_doctorprofile_user_id_c94c2ef1_fk` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `users_otprecord`
--
ALTER TABLE `users_otprecord`
  ADD CONSTRAINT `users_otprecord_user_id_73b50db7_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `users_patientprofile`
--
ALTER TABLE `users_patientprofile`
  ADD CONSTRAINT `users_patientprofile_user_id_8ec3f626_fk` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `users_user_groups`
--
ALTER TABLE `users_user_groups`
  ADD CONSTRAINT `users_user_groups_group_id_9afc8d0e_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `users_user_groups_user_id_5f6f5a90_fk` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`);

--
-- Constraints for table `users_user_user_permissions`
--
ALTER TABLE `users_user_user_permissions`
  ADD CONSTRAINT `users_user_user_perm_permission_id_0b93982e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `users_user_user_permissions_user_id_20aca447_fk` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
