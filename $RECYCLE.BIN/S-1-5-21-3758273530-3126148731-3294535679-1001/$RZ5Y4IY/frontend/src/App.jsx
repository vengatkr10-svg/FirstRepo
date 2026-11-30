import './App.css'

function App() {
  return (
    <div>
      <nav className="navbar">
        <h2>JobPortal</h2>

        <div className="nav-links">
          <a href="#">Home</a>
          <a href="#">Find Jobs</a>
          <a href="#">About</a>
          <a href="#">Contact</a>
        </div>

        <div>
          <button>Login</button>
          <button>Register</button>
        </div>
      </nav>

      <section className="hero">
        <h1>Find Your Dream Job</h1>
        <p>
          Discover thousands of job opportunities
          and build your career with us.
        </p>

        <button>Explore Jobs</button>

        <div className="search-box">
  <input
    type="text"
    placeholder="Enter Job Title"
  />

  <input
    type="text"
    placeholder="Enter Location"
  />

  <button>Search Jobs</button>
</div>
      </section>
      <section className="featured-jobs">
  <h2>Featured Jobs</h2>

  <div className="job-container">

    <div className="job-card">
      <h3>Python Developer</h3>
      <p>ABC Technologies</p>
      <p>Location: Chennai</p>
      <p>Salary: ₹25,000 - ₹40,000</p>
      <button>Apply Now</button>
    </div>

    <div className="job-card">
      <h3>React Developer</h3>
      <p>XYZ Solutions</p>
      <p>Location: Bangalore</p>
      <p>Salary: ₹30,000 - ₹45,000</p>
      <button>Apply Now</button>
    </div>

    <div className="job-card">
      <h3>Full Stack Developer</h3>
      <p>Tech Company</p>
      <p>Location: Coimbatore</p>
      <p>Salary: ₹35,000 - ₹50,000</p>
      <button>Apply Now</button>
    </div>

  </div>
</section>
    </div>
  )
}

export default App