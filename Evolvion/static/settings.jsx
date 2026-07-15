import React, { useState, useEffect } from "react";
import { createRoot } from "react-dom/client";


function Settings() {

    const [page, setPage] = useState("settings");
    const [user, setUser] = useState(window.user);


    useEffect(() => {

        const openProfileHandler = () => {
            setPage("settings");
        };

        window.addEventListener("opensettings", openProfileHandler);

        return () => {
            window.removeEventListener("opensettings", openProfileHandler);
        };

    }, []);
    
    
    useEffect(() => {

        const openProfileHandler = () => {
            setPage("profile");
        };

        window.addEventListener("openProfile", openProfileHandler);

        return () => {
            window.removeEventListener("openProfile", openProfileHandler);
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
        {page === "settings" && (
            <div className="content">
                <h1>Account Settings</h1>
                <h3>Select an option from the menu</h3>
            </div>
        )}

        {page === "profile" && (
            <div className="profile-page">

                <h1 className="profile-title">
                    Profile Information
                </h1>

                <form 
                    className="profile-form" 
                    action="/settings" 
                    method="POST"
                >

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
    <Settings />
);

window.openProfile = function () {
    console.log("Profile clicked");
    window.dispatchEvent(new Event("openProfile"));
};