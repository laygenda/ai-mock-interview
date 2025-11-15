import { useState } from 'react';
import { generateInterviewQuestions } from './services/apiService';
import Spinner from './components/Spinner'; // Komponen spinner kita

function App() {
  // === STATE UNTUK FORM ===
  const [role, setRole] = useState('Data Analyst');
  const [level, setLevel] = useState('Junior');
  const [description, setDescription] = useState('');

  // === STATE UNTUK HASIL ===
  const [questions, setQuestions] = useState([]); // Menyimpan hasil pertanyaan
  const [isLoading, setIsLoading] = useState(false); // Status loading
  const [error, setError] = useState(null); // Menyimpan pesan error

  /**
   * Fungsi yang dipanggil saat tombol submit di-klik
   */
  const handleSubmit = async (e) => {
    e.preventDefault(); // Mencegah halaman refresh
    
    // 1. Set status loading
    setIsLoading(true);
    setError(null);
    setQuestions([]); // Kosongkan hasil sebelumnya

    try {
      // 2. Panggil API service
      const data = await generateInterviewQuestions(role, level, description);
      
      // 3. Simpan hasil ke state
      setQuestions(data.generated_questions);
      
    } catch (err) {
      // 4. Jika gagal, simpan pesan error
      setError('Gagal mengambil pertanyaan. Pastikan server backend Anda berjalan.');
      console.error(err);
    } finally {
      // 5. Matikan status loading (baik sukses maupun gagal)
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto">
      <h1 className="text-4xl font-bold text-center mb-8 text-blue-400">
        🤖 AI Mock Interview Generator
      </h1>
      
      {/* === FORM INPUT === */}
      <form onSubmit={handleSubmit} className="bg-gray-800 p-6 rounded-lg shadow-xl mb-8">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
          {/* Role Dropdown */}
          <div>
            <label htmlFor="role" className="block text-sm font-medium mb-2">Role</label>
            <select
              id="role"
              value={role}
              onChange={(e) => setRole(e.target.value)}
              className="w-full p-3 rounded bg-gray-700 border border-gray-600 focus:border-blue-500 focus:ring-blue-500"
            >
              <option value="Data Analyst">Data Analyst</option>
              <option value="Data Engineer">Data Engineer</option>
              <option value="ML Engineer">ML Engineer</option>
            </select>
          </div>
          
          {/* Level Dropdown */}
          <div>
            <label htmlFor="level" className="block text-sm font-medium mb-2">Level</label>
            <select
              id="level"
              value={level}
              onChange={(e) => setLevel(e.target.value)}
              className="w-full p-3 rounded bg-gray-700 border border-gray-600 focus:border-blue-500 focus:ring-blue-500"
            >
              <option value="Junior">Junior</option>
              <option value="Senior">Senior</option>
            </select>
          </div>
        </div>

        {/* Description Text Area */}
        <div className="mb-4">
          <label htmlFor="description" className="block text-sm font-medium mb-2">
            Deskripsi Diri (Proyek, Skills, Pengalaman)
          </label>
          <textarea
            id="description"
            rows="5"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className="w-full p-3 rounded bg-gray-700 border border-gray-600 focus:border-blue-500 focus:ring-blue-500"
            placeholder="Contoh: Saya seorang mahasiswa sains data yang terbiasa dengan Python, SQL, dan Tableau. Proyek terakhir saya menganalisis churn rate..."
            required
          />
        </div>

        {/* Submit Button */}
        <button
          type="submit"
          disabled={isLoading}
          className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-3 px-4 rounded-lg transition duration-300 disabled:bg-gray-500 disabled:cursor-not-allowed"
        >
          {isLoading ? 'Sedang Memproses...' : 'Buat Pertanyaan'}
        </button>
      </form>

      {/* === BAGIAN HASIL === */}
      <div className="mt-8">
        
        {/* Loading State */}
        {isLoading && (
          <div className="flex justify-center items-center py-10">
            <Spinner />
          </div>
        )}
        
        {/* Error State */}
        {error && (
          <div className="text-red-400 text-center p-4 bg-red-900 bg-opacity-50 rounded-lg">
            <strong>Error:</strong> {error}
          </div>
        )}

        {/* Success State */}
        {questions.length > 0 && !isLoading && (
          <div className="bg-gray-800 p-6 rounded-lg shadow-xl">
            <h2 className="text-2xl font-semibold mb-4 text-green-400">Pertanyaan Untuk Anda:</h2>
            <ul className="list-decimal list-inside space-y-5">
              
              {questions.map((q, index) => (
                <li key={index} className="border-b border-gray-700 pb-3">
                  {/* Tag Sumber Pertanyaan */}
                  <span 
                    className={`text-xs font-semibold px-3 py-1 rounded-full ${
                      q.source.includes('static') 
                      ? 'bg-green-800 text-green-200' 
                      : 'bg-purple-800 text-purple-200'
                    }`}
                  >
                    {q.source}
                  </span>
                  
                  {/* Teks Pertanyaan */}
                  <p className="mt-2 text-gray-300 text-lg">
                    {q.text}
                  </p>
                </li>
              ))}
              
            </ul>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;