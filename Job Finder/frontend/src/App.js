import './App.css';
function Home() {
  return (
    <div>
      {/* Header */}
      <div className="nav">
        <header className="container">
          <div className="navbar">
            <h2>Job Portal</h2>

            <nav>
              <a href="/">HOME</a>
              <a href="/">FINDJOBS</a>
              <a href="/">ABOUT</a>
              <a href="/">CONTACT</a>
            </nav>

            <div>
              <button className="btn">Login</button>
              <button className="btn">Register</button>
            </div>
          </div>
        </header>
      </div>

      {/* Hero Section */}
      <div className="container">
        <section className="hero">
          <h1>Find Your Dream Job</h1>
          <p>Discover thousands of job opportunities</p>

          <div>
            <input
              type="text"
              placeholder="Job title or keywords"
            />
            <br />

            <input
              type="text"
              placeholder="Location"
            />
            <br />

            <button>
              <b>Search</b>
            </button>
          </div>
        </section>
      </div>
    </div>
  );
}
export default Home
