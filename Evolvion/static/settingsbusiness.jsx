import React, { useState, useEffect } from "react";
import { createRoot } from "react-dom/client";


function Settingsbusiness(){

    const [page, setPage] = useState("settingsbusiness");
    const [user, setUser] = useState(window.user); 


    useEffect(() => {

        const openProfileHandler = () => {
            setPage("settingsbusiness");
        };

        window.addEventListener("opensettingsbusiness", openProfileHandler);

        return () => {
            window.removeEventListener("opensettingsbusiness", openProfileHandler);
        };

    }, []);
    
    
    useEffect(() => {

        const openProfileHandler = () => {
            setPage("profilebusiness");
        };

        window.addEventListener("openProfilebusiness", openProfileHandler);

        return () => {
            window.removeEventListener("openProfilebusiness", openProfileHandler);
        };

    }, []);

    const handleChange = (e) => {
        setUser({
            ...user,
            [e.target.name]: e.target.value
        });
    };

    return (
    <>
        {page === "settingsbusiness" && (
            <div className="content">
                <h1>Business Settings</h1>
                <h3>Select an option from the menu</h3>
            </div>
        )}

        {page === "profilebusiness" && (
            <div className="profile-page">

                <h1 className="profile-title">
                    Profile Information
                </h1>

                <form className="profile-form" action="/settingsbusiness" method="POST">

                    <div className="profile-container">

                        <div className="info-box">
                            <label>
                                Username
                            </label>

                            <input
                                name="username"
                                value={user.username}
                                onChange={handleChange}
                            />
                        </div>


                        <div className="info-box">
                            <label>
                                First Name
                            </label>

                            <input
                                name="firstname"
                                value={user.firstname}
                                onChange={handleChange}
                            />
                        </div>


                        <div className="info-box">
                            <label>
                                Last Name
                            </label>

                            <input
                                name="lastname"
                                value={user.lastname}
                                onChange={handleChange}
                            />
                        </div>


                        <div className="info-box">
                            <label>
                                Email
                            </label>

                            <input
                                name="email"
                                value={user.email}
                                onChange={handleChange}
                            />
                        </div>

                    </div>


                    <button 
                        type="submit"
                        className="save-btn"
                    >
                        Save Changes
                    </button>

                </form>

            </div>
        )}
    </>
);
}

createRoot(
    document.getElementById("settings-content")
).render(
    <Settingsbusiness />
);

window.openProfilebusiness = function () {
    console.log("Profile clicked");
    window.dispatchEvent(new Event("openProfilebusiness"));
};