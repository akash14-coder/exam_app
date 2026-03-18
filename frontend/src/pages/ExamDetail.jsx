import { useState, useEffect, useContext } from 'react';
import { useParams, Link } from 'react-router-dom';
import api from '../api/axiosConfig';
import { AuthContext } from '../context/AuthContext';
import { Calendar, FileText, CheckCircle, ExternalLink, Bookmark, ArrowLeft, Building2 } from 'lucide-react';

const ExamDetail = () => {
  const { id } = useParams();
  const { user } = useContext(AuthContext);
  const [exam, setExam] = useState(null);
  const [loading, setLoading] = useState(true);
  const [isBookmarked, setIsBookmarked] = useState(false);

  useEffect(() => {
    fetchExam();
  }, [id]);

  useEffect(() => {
    if (user && user.profile && exam) {
      setIsBookmarked((user.profile.bookmarks || []).includes(exam.id));
    }
  }, [user, exam]);

  const fetchExam = async () => {
    try {
      const res = await api.get(`exams/${id}/`);
      setExam(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const toggleBookmark = async () => {
    if (!user) return alert("Please login to bookmark exams.");
    try {
      await api.post(`users/bookmark/`, { exam_id: exam.id });
      setIsBookmarked(!isBookmarked);
    } catch (err) {
      console.error(err);
    }
  };

  if (loading) return (
    <div className="pt-24 min-h-screen flex justify-center bg-light-bg">
      <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-navy-blue mt-20"></div>
    </div>
  );

  if (!exam) return <div className="pt-24 text-center">Exam not found</div>;

  return (
    <div className="min-h-screen bg-light-bg pt-20 pb-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        
        {/* Back Link */}
        <Link to="/exams" className="inline-flex items-center text-gray-500 hover:text-navy-blue mb-6 transition-colors">
          <ArrowLeft className="w-4 h-4 mr-2" /> Back to Exams
        </Link>
        
        {/* Header Section */}
        <div className="bg-white rounded-3xl p-8 sm:p-10 shadow-sm border border-gray-100 mb-8 relative overflow-hidden">
          <div className="absolute top-0 left-0 w-2 h-full bg-india-saffron"></div>
          
          <div className="flex flex-col md:flex-row justify-between items-start md:items-center">
            <div className="mb-6 md:mb-0">
              <span className="px-3 py-1 bg-blue-50 text-navy-blue text-xs font-semibold rounded-full border border-blue-100 mb-4 inline-block">
                {exam.category}
              </span>
              <h1 className="text-3xl sm:text-4xl font-extrabold text-navy-blue mb-2">{exam.name}</h1>
              <div className="flex items-center text-gray-600">
                <Building2 className="w-5 h-5 mr-2 text-gray-400" />
                <span><span className="font-medium text-gray-800">Conducted by:</span> {exam.conducting_body}</span>
              </div>
            </div>
            
             <button
              onClick={toggleBookmark}
              className={`flex items-center px-6 py-3 rounded-xl font-medium transition-all ${
                isBookmarked 
                  ? 'bg-india-saffron/10 text-india-saffron hover:bg-india-saffron/20 border border-india-saffron/20' 
                  : 'bg-white border border-gray-200 text-gray-700 hover:bg-gray-50 shadow-sm'
              }`}
            >
              <Bookmark className={`w-5 h-5 mr-2 ${isBookmarked ? 'fill-current' : ''}`} />
              {isBookmarked ? 'Saved' : 'Save Exam'}
            </button>
          </div>
          
          {exam.official_link && (
            <div className="mt-8 pt-6 border-t border-gray-50">
              <a 
                href={exam.official_link} 
                target="_blank" 
                rel="noreferrer"
                className="inline-flex items-center text-navy-blue hover:text-blue-800 font-medium transition-colors"
              >
                Visit Official Website <ExternalLink className="w-4 h-4 ml-2" />
              </a>
            </div>
          )}
        </div>

        {/* Info Grid */}
        <div className="grid md:grid-cols-3 gap-8">
          
          {/* Main Info */}
          <div className="md:col-span-2 space-y-8">
            <div className="bg-white p-8 rounded-2xl shadow-sm border border-gray-100">
               <h2 className="text-xl font-bold text-gray-900 mb-4 flex items-center">
                 <CheckCircle className="w-5 h-5 text-india-green mr-2" />
                 Eligibility Criteria
               </h2>
               <p className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                 {exam.eligibility || 'Not specified.'}
               </p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-sm border border-gray-100">
               <h2 className="text-xl font-bold text-gray-900 mb-4 flex items-center">
                 <FileText className="w-5 h-5 text-gray-400 mr-2" />
                 Syllabus & Pattern
               </h2>
               <p className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                 {exam.syllabus || 'Not specified.'}
               </p>
            </div>
          </div>

          {/* Sidebar */}
          <div className="space-y-8">
            {/* Dates Card */}
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
              <h3 className="text-lg font-bold text-navy-blue mb-4 flex items-center">
                <Calendar className="w-5 h-5 mr-2 text-india-saffron" />
                Important Dates
              </h3>
              
              {!exam.dates || exam.dates.length === 0 ? (
                <p className="text-sm text-gray-500 italic">No dates announced yet.</p>
              ) : (
                <ul className="space-y-4 text-sm">
                  {exam.dates.map((dateObj) => (
                    <li key={dateObj.id} className="flex flex-col border-b border-gray-50 pb-3 last:border-0 last:pb-0">
                      <span className="font-medium text-gray-900 mb-1">{dateObj.date_type.replace('_', ' ')}</span>
                      <span className="text-gray-600">{dateObj.date}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>

            {/* Quick Stats */}
            <div className="bg-gradient-to-br from-navy-blue to-blue-800 p-6 rounded-2xl shadow-md text-white">
              <h3 className="text-lg font-bold mb-2">Vacancies</h3>
              <p className="text-3xl font-extrabold text-white">
                {exam.vacancies || 'TBA'}
              </p>
              <p className="text-blue-200 text-sm mt-2 opacity-80">
                Subject to official notification.
              </p>
            </div>
          </div>

        </div>
      </div>
    </div>
  );
};

export default ExamDetail;
