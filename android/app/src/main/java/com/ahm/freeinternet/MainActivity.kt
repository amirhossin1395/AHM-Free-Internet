package com.ahm.freeinternet

import android.app.Activity
import android.os.Bundle
import android.graphics.Color
import android.view.Gravity
import android.widget.LinearLayout
import android.widget.TextView

class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setPadding(32, 32, 32, 32)
            setBackgroundColor(Color.rgb(7, 17, 31))
        }
        val title = TextView(this).apply {
            text = "AHM FREE INTERNET"
            textSize = 25f
            setTextColor(Color.rgb(98, 220, 255))
            gravity = Gravity.CENTER
        }
        val status = TextView(this).apply {
            text = "Android prototype 0.1.0\n\nThis app is not yet a mesh node and does not provide Internet sharing.\n\nTraffic forwarding is not available in this build."
            textSize = 15f
            setTextColor(Color.WHITE)
            gravity = Gravity.CENTER
            setPadding(0, 24, 0, 0)
        }
        root.addView(title)
        root.addView(status)
        setContentView(root)
    }
}
