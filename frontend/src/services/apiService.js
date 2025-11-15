import axios from 'axios';

// Alamat API backend Anda yang sedang berjalan
// Pastikan prefix /api/v1 sesuai dengan yang ada di main.py
const API_URL = "http://127.0.0.1:8000/api/v1/generate_questions";

/**
 * Mengirim data form ke API backend FastAPI
 * * @param {string} role Role pekerjaan (misal: "Data Analyst")
 * @param {string} level Level pekerjaan (misal: "Junior")
 * @param {string} user_description Deskripsi diri dari user
 * @returns {Promise<object>} Data response dari API (berisi generated_questions)
 */
export const generateInterviewQuestions = async (role, level, user_description) => {
  
  // 1. Siapkan data untuk dikirim (sesuai schema Pydantic 'InterviewRequest')
  const requestData = {
    role: role,
    level: level,
    user_description: user_description
  };
  
  console.log("Mengirim data ke backend:", requestData);
  
  try {
    // 2. Lakukan POST request menggunakan axios
    const response = await axios.post(API_URL, requestData);
    
    // 3. Kembalikan data yang sukses diterima
    console.log("Menerima respon dari backend:", response.data);
    return response.data; // Ini adalah object { generated_questions: [...] }
    
  } catch (error) {
    console.error("Terjadi error saat memanggil API:", error);
    
    // Jika ada error, lempar kembali agar bisa ditangkap oleh UI
    throw error;
  }
};