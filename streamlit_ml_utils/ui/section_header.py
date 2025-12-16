# section headers for streamlit apps

import streamlit as st
from typing import Optional


def section_header(
    title: str,
    icon: Optional[str] = None,
    description: Optional[str] = None,
    divider: bool = True,
) -> None:
    # display a section header
    # title: section title
    # icon: icon to display before title
    # description: description text below title
    # divider: show divider below header
    if icon:
        st.markdown(f"### {icon} {title}")
    else:
        st.markdown(f"### {title}")
    
    if description:
        st.caption(description)
    
    if divider:
        st.divider()

