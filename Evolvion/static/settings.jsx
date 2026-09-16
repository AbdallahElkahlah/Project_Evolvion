import React, { useState, useEffect } from "react";
import { createRoot } from "react-dom/client";


function Settings({ isBusiness = false}) {

    const [page, setPage] = useState(isBusiness ? "settingsbusiness": "settings");
    const [user, setUser] = useState(window.user);  


    useEffect(() => {

        const openProfileHandler = () => {
            setPage(isBusiness ? "settingsbusiness": "settings");
        };

        window.addEventListener(isBusiness ? "opensettingsbusiness" : "opensettings", openProfileHandler);

        return () => {
            window.removeEventListener(isBusiness ? "opensettingsbusiness" : "opensettings", openProfileHandler);
        };

    }, []);
    
    
    useEffect(() => {

        const openProfileHandler = () => {
            setPage(isBusiness ? "profilebusiness": "profile");
        };

        window.addEventListener(isBusiness ? "openProfilebusiness": "openProfile", openProfileHandler);

        return () => {
            window.removeEventListener(isBusiness ? "openProfilebusiness": "openProfile", openProfileHandler);
        };

    }, []);

    const handleChange = (e) => {
        setUser({
            ...user,
            [e.target.name]: e.target.value
        });
    };

    const profilespage = isBusiness ? "profilebusiness": "profile";
    const settingspage = isBusiness ? "settingsbusiness": "settings";

    return (
    <>
        {page === settingspage && (
            <div className="content">
                <h1>{isBusiness ? "Business Settings": "Account Settings"}</h1>
                <h3>Select an option from the menu</h3>
            </div>
        )}

        {page === profilespage && (
            <div className="profile-page">

                <h1 className="profile-title">
                    Profile Information
                </h1>

                <form className="profile-form" action={isBusiness ? "/settingsbusiness" : "/settings"} method="POST">

                    <div className="profile-container">

                        <div className="info-box">
                            <label>
                                Username
                            </label>

                            <input
                                name="username"
                                value={user?.username}
                                onChange={handleChange}
                            />
                        </div>


                        <div className="info-box">
                            <label>
                                First Name
                            </label>

                            <input
                                name="firstname"
                                value={user?.firstname}
                                onChange={handleChange}
                            />
                        </div>


                        <div className="info-box">
                            <label>
                                Last Name
                            </label>

                            <input
                                name="lastname"
                                value={user?.lastname}
                                onChange={handleChange}
                            />
                        </div>


                        <div className="info-box">
                            <label>
                                Email
                            </label>

                            <input
                                name="email"
                                value={user?.email}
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
    <Settings isBusiness={window.isBusiness} />
);

window.openProfile = function () {
    console.log("Profile clicked");
    window.dispatchEvent(new Event("openProfile"));
};

window.openProfilebusiness = function () {
    console.log("Profile clicked");
    window.dispatchEvent(new Event("openProfilebusiness"));
};