import React from 'react';

/**
 * Komponen loading spinner sederhana menggunakan Tailwind
 */
const Spinner = () => (
  <div 
    className="w-12 h-12 border-4 border-t-blue-500 border-gray-600 rounded-full animate-spin"
    role="status"
  >
    <span className="sr-only">Loading...</span>
  </div>
);

export default Spinner;