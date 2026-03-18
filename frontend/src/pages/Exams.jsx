import { useState, useEffect } from 'react';
import api from '../api/axiosConfig';
import { Search, Filter, Calendar, ExternalLink } from 'lucide-react';
import { Link } from 'react-router-dom';

const Exams = () => {
  const [exams, setExams] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [categoryFilter, setCategoryFilter] = useState('');

  useEffect(() => {
    fetchExams();
  }, [categoryFilter, searchTerm]);

  const fetchExams = async () => {
    try {
      setLoading(true);
      let url = 'exams/';
      if (categoryFilter || searchTerm) {
        const params = new URLSearchParams();
        if (categoryFilter) params.append('category', categoryFilter);
        if (searchTerm) params.append('search', searchTerm);
        url += `?${params.toString()}`;
      }
      const res = await api.get(url);
      setExams(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-light-bg pt-20 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto py-8">
        
        {/* Header & Filters */}
        <div className="flex flex-col md:flex-row justify-between items-start md:items-center mb-8 space-y-4 md:space-y-0">
          <div>
            <h1 className="text-3xl font-bold text-navy-blue">Exam Directory</h1>
            <p className="text-gray-600 mt-1">Find your next target examination</p>
          </div>
          
          <div className="flex flex-col sm:flex-row space-y-3 sm:space-y-0 sm:space-x-4 w-full md:w-auto">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 h-5 w-5" />
              <input 
                type="text" 
                placeholder="Search exams..." 
                className="pl-10 pr-4 py-2 border border-gray-300 rounded-lg w-full sm:w-64 focus:ring-2 focus:ring-navy-blue focus:border-transparent outline-none transition-shadow"
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
              />
            </div>
            
            <div className="relative">
              <Filter className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 h-5 w-5" />
              <select 
                className="pl-10 pr-8 py-2 border border-gray-300 rounded-lg appearance-none bg-white focus:ring-2 focus:ring-navy-blue focus:border-transparent outline-none w-full sm:w-48"
                value={categoryFilter}
                onChange={(e) => setCategoryFilter(e.target.value)}
              >
                <option value="">All Categories</option>
                <option value="CENTRAL">Central Govt.</option>
                <option value="STATE">State Govt.</option>
                <option value="DEFENCE">Defence</option>
                <option value="BANKING">Banking</option>
                <option value="ENGINEERING">Engineering</option>
                <option value="MEDICAL">Medical</option>
                <option value="MANAGEMENT">Management</option>
                <option value="LAW">Law</option>
                <option value="TEACHING">Teaching</option>
              </select>
            </div>
          </div>
        </div>

        {/* Exams Grid */}
        {loading ? (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {[1, 2, 3, 4, 5, 6].map((i) => (
              <div key={i} className="animate-pulse bg-white p-6 rounded-2xl shadow-sm border border-gray-100 h-64"></div>
            ))}
          </div>
        ) : exams.length === 0 ? (
          <div className="text-center py-20 bg-white rounded-2xl border border-gray-100">
            <h3 className="text-xl font-semibold text-gray-700">No exams found</h3>
            <p className="text-gray-500 mt-2">Try adjusting your filters or search terms.</p>
          </div>
        ) : (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {exams.map((exam) => (
              <div key={exam.id} className="bg-white rounded-2xl p-6 shadow-sm border border-gray-100 hover:shadow-md transition-all flex flex-col pt-8">
                <div className="flex justify-between items-start mb-4">
                  <h3 className="text-xl font-bold text-navy-blue line-clamp-2">{exam.name}</h3>
                  <span className="px-3 py-1 bg-blue-50 text-navy-blue text-xs font-semibold rounded-full border border-blue-100 whitespace-nowrap ml-2">
                    {exam.category}
                  </span>
                </div>
                
                <p className="text-sm text-gray-600 mb-4 line-clamp-2">
                  <span className="font-semibold text-gray-800">Conducted by:</span> {exam.conducting_body}
                </p>

                <div className="mt-auto pt-4 border-t border-gray-50 flex items-center justify-between">
                  <div className="text-sm text-gray-500 flex items-center">
                    <Calendar className="w-4 h-4 mr-1 text-india-saffron" />
                    {exam.dates && exam.dates.length > 0 ? (
                      <span className="truncate max-w-[120px]">
                        {exam.dates.find(d => d.date_type === 'EXAM')?.date || 'Date TBA'}
                      </span>
                    ) : 'Date TBA'}
                  </div>
                  <Link 
                    to={`/exams/${exam.id}`}
                    className="text-india-green hover:text-green-700 font-medium text-sm flex items-center transition-colors"
                  >
                    View Details <ExternalLink className="w-4 h-4 ml-1" />
                  </Link>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Exams;
