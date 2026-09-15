const path = require("path")

module.exports = {

    mode: "development",

    entry: {
        settings: "./Evolvion/static/settings.jsx",
        settingsbusiness: "./Evolvion/static/settingsbusiness.jsx"
    },

    output: {
        path: path.resolve(__dirname, "evolvion/static"),
        filename: "[name].bundle.js"
    },

    module: {
        rules: [
            {
                test: /\.jsx$/,
                exclude: /node_modules/,
                use: {
                    loader: "babel-loader",
                    options: {
                        presets: [
                            "@babel/preset-env",
                            "@babel/preset-react"
                        ]
                    }
                }
            }
        ]
    },

    resolve: {
        extensions: [".js", ".jsx"]
    }

};