import React from 'react';
function JobSeekerRegister(){
    return(
        <div className='container'>
            <h2>jobseekerregister</h2>
            <form>
                <input type='text' placeholder='Enter Your Name'/><br></br>
                <input type='email' placeholder='Enter Your Email'/><br></br>
                <input type='number' placeholder='Enter Phone Number'/><br></br>
                <input type='password' placeholder='Enter password'/><br></br>
                <input type='password' placeholder='Confirm Password'/><br></br>
                <button>Submit</button>
            </form>
        </div>
    )
}
export default JobSeekerRegister;